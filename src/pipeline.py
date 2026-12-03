"""Reproducible exploratory pipeline with separate execution and data status."""
import argparse
import csv
import hashlib
import json
import math
import os
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from src.data_validation import ValidationError, audit
from src.scientific_qc import aggregate, clr, load_complete_pairs, scientific_audit
from src.visualisation import composition_svg, paired_difference_svg, pca_svg

PYTHON_VERSION = (3, 12, 3)
NUMPY_VERSION = '2.2.6'
ROOT = Path(__file__).resolve().parents[1]
DETERMINISTIC_NAMES = ('analysis_summary.json', 'paired_descriptive.json',
                       'sample_reconciliation.csv')


def require_environment():
    if sys.version_info[:3] != PYTHON_VERSION or np.__version__ != NUMPY_VERSION:
        raise ValidationError('Use Python 3.12.3 and NumPy 2.2.6 (requirements-analysis.txt)')
    # Set before process start to control numerical-library parallelism.
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        if os.environ.get(key) != '1':
            raise ValidationError(f'Set {key}=1 before starting Python')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n',
                    encoding='utf-8')


def pca(transformed):
    """Unscaled PCA on CLR features; deterministic orientation of displayed axes."""
    x = np.asarray(transformed, dtype=np.float64)
    if x.ndim != 2 or min(x.shape) < 2 or not np.isfinite(x).all():
        raise ValidationError('PCA requires a finite two-dimensional matrix')
    centered = x - x.mean(axis=0)
    u, s, vt = np.linalg.svd(centered, full_matrices=False)
    energy = float(np.sum(s ** 2))
    if not math.isfinite(energy) or energy <= 0:
        raise ValidationError('PCA has no finite nonzero total variance')
    scores = u[:, :2] * s[:2]
    loadings = vt[:2].copy()
    for i in range(2):
        pivot = int(np.argmax(np.abs(loadings[i])))
        if loadings[i, pivot] < 0:
            loadings[i] *= -1
            scores[:, i] *= -1
    ratios = (s[:2] ** 2 / energy).tolist()
    if not np.allclose(scores.mean(axis=0), 0, atol=1e-10):
        raise ValidationError('PCA scores did not center')
    if not np.allclose(loadings @ loadings.T, np.eye(2), atol=1e-10):
        raise ValidationError('PCA loadings did not orthonormalize')
    # Distinct singular values are needed for a stable two-dimensional orientation.
    separated = bool(s[0] - s[1] > s[0] * 1e-10 and
                     (len(s) == 2 or s[1] - s[2] > s[0] * 1e-10))
    return scores, ratios, separated


def stable_float(value):
    # Fixed output precision; avoids irrelevant final floating-point digits.
    return round(float(value), 10)


def run_pipeline(root, output_dir):
    require_environment()
    root = Path(root).resolve()
    output_dir = Path(output_dir).resolve()
    private_root = (root / 'qc_output').resolve()
    if private_root not in output_dir.parents:
        raise ValidationError('Output directory must be a new subdirectory of qc_output/')
    if output_dir.exists():
        raise ValidationError('Output directory already exists; preserve the previous run')
    input_report, reconciliation = audit(root)
    scientific, paired = scientific_audit(root)
    matrix, features, annotations, pairs = load_complete_pairs(root)
    if len(matrix) != pairs * 2:
        raise ValidationError('Pair ordering did not reconcile')
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    # Reserve the destination atomically. Keep results local; a failure is
    # marked rather than overwriting a previous run.
    output_dir.mkdir(exist_ok=False)
    try:
        summary = {
            'status': 'REVIEW',
            'scope': 'Exploratory paired tissue analysis; no clinical or GxP release claim',
            'complete_pairs': pairs,
            'samples': scientific['sample_reconciliation'],
            'counts_before_aggregation': scientific['counts_before_aggregation'],
            'aggregation': scientific['aggregation'],
            'sensitivity': scientific['sensitivity'],
            'pca': {},
        }
        write_json(output_dir / 'input_qc.json', input_report)
        write_json(output_dir / 'scientific_qc.json', scientific)
        write_json(output_dir / 'paired_descriptive.json', paired)
        with (output_dir / 'sample_reconciliation.csv').open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['SampleID', 'status'])
            writer.writerows(reconciliation)
        for scenario in scientific['sensitivity']:
            if scenario['status'] != 'EVALUATED':
                raise ValidationError('A declared PCA scenario is not evaluable')
            name = scenario['scenario']
            transformed, nfeatures = clr(matrix, scenario['zero_replacement'],
                                         scenario['min_prevalence'], scenario['drop_all_zero'])
            if nfeatures != scenario['features']:
                raise ValidationError('PCA feature count differs from QC')
            scores, ratios, separated = pca(transformed)
            summary['pca'][name] = {
                'samples': len(scores), 'features': nfeatures,
                'explained_variance_ratio': [stable_float(v) for v in ratios],
                'axes_well_separated': separated,
            }
            if not separated:
                raise ValidationError(f'PCA axes not uniquely separated for {name}')
            rounded = [[stable_float(v) for v in row] for row in scores]
            (output_dir / f'pca_{name}.svg').write_text(
                pca_svg(rounded, ratios, name), encoding='utf-8')
            with (output_dir / f'pca_{name}.csv').open('w', encoding='utf-8', newline='') as f:
                writer = csv.writer(f, lineterminator='\n')
                writer.writerow(['pair_ordinal', 'tissue', 'PC1', 'PC2'])
                for i, row in enumerate(rounded):
                    writer.writerow([i // 2 + 1, 'Nonaffected' if i % 2 == 0 else 'Tumour', *row])
        for rank in ('Family', 'Order'):
            names, grouped, _ = aggregate(matrix, features, annotations, rank)
            (output_dir / f'composition_{rank.lower()}.svg').write_text(
                composition_svg(names, grouped, rank), encoding='utf-8')
            (output_dir / f'paired_difference_{rank.lower()}.svg').write_text(
                paired_difference_svg(names, grouped, paired[rank], rank), encoding='utf-8')
        write_json(output_dir / 'analysis_summary.json', summary)
        # Recheck source files at the end; never silently accept mutated inputs.
        final_report, _ = audit(root)
        if input_report['sha256'] != final_report['sha256']:
            raise ValidationError('Inputs changed during execution')
        source_paths = ['src/data_validation.py', 'src/scientific_qc.py',
                        'src/pipeline.py', 'src/visualisation.py',
                        'src/verify_reproducibility.py', 'requirements-analysis.txt', '.python-version']
        outputs = {p.name: sha(p) for p in sorted(output_dir.iterdir()) if p.is_file()}
        deterministic = sorted(name for name in outputs if name in DETERMINISTIC_NAMES
                               or name.endswith('.svg') or name.startswith('pca_'))
        manifest = {
            'status': 'REVIEW', 'generated_utc': datetime.now(timezone.utc).isoformat(),
            'python': platform.python_version(), 'numpy': np.__version__,
            'platform': platform.platform(), 'input_sha256': input_report['sha256'],
            'source_sha256': {name: sha(root / name) for name in source_paths},
            'thread_settings': {key: os.environ[key] for key in
                                ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS')},
            'output_sha256': outputs, 'deterministic_outputs': deterministic,
        }
        write_json(output_dir / 'run_manifest.json', manifest)
        return summary
    except Exception:
        (output_dir / 'INCOMPLETE_RUN.txt').write_text(
            'Execution failed. Retain for investigation; do not use partial outputs.\n', encoding='utf-8')
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output-dir', type=Path, required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--exploratory', action='store_true', help='Run the bounded academic analysis')
    mode.add_argument('--allow-review', action='store_true', help='Legacy option; success returns exit 2')
    args = parser.parse_args()
    try:
        summary = run_pipeline(args.root, args.output_dir)
        print(json.dumps({'technical_execution': 'PASS', 'data_disposition': 'REVIEW',
                          'complete_pairs': summary['complete_pairs'],
                          'counts_before_aggregation': summary['counts_before_aggregation'],
                          'pca': summary['pca']}, indent=2, allow_nan=False))
        return 2 if args.allow_review else 0
    except (OSError, ValueError, csv.Error, np.linalg.LinAlgError) as exc:
        print(json.dumps({'technical_execution': 'FAIL', 'reason': str(exc)}), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
