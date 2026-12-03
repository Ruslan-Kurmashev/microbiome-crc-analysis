"""Check exact repeated-run output and all recorded file fingerprints."""
import argparse
import csv
import math
import xml.etree.ElementTree as ET
import hashlib
import json
from pathlib import Path



SCENARIOS = ('legacy', 'zero_0.5', 'zero_1', 'drop_all_zero', 'prevalence_5pct')
FIGURES = {f'pca_{s}.svg' for s in SCENARIOS} | {
    f'{kind}_{rank}.svg' for kind in ('composition', 'paired_difference')
    for rank in ('family', 'order')}
DETERMINISTIC = FIGURES | {f'pca_{s}.csv' for s in SCENARIOS} | {
    'analysis_summary.json', 'paired_descriptive.json', 'sample_reconciliation.csv'}
EXPECTED = DETERMINISTIC | {'input_qc.json', 'scientific_qc.json'}


def validate_pipeline_outputs(path):
    path = Path(path)
    manifest = json.loads((path / 'run_manifest.json').read_text(encoding='utf-8'))
    if set(manifest['output_sha256']) != EXPECTED:
        raise ValueError('Missing or unexpected pipeline output')
    if set(manifest['deterministic_outputs']) != DETERMINISTIC:
        raise ValueError('Incomplete deterministic output declaration')
    summary = json.loads((path / 'analysis_summary.json').read_text(encoding='utf-8'))
    pairs = summary['complete_pairs']
    if pairs < 1 or set(summary['pca']) != set(SCENARIOS):
        raise ValueError('Unexpected PCA scenarios or pair count')
    for name in FIGURES:
        if ET.parse(path / name).getroot().tag != '{http://www.w3.org/2000/svg}svg':
            raise ValueError(f'Invalid SVG root: {name}')
    for scenario in SCENARIOS:
        with (path / f'pca_{scenario}.csv').open(encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != ['pair_ordinal', 'tissue', 'PC1', 'PC2']:
                raise ValueError('Unexpected PCA CSV schema')
            rows = list(reader)
        if len(rows) != pairs * 2 or summary['pca'][scenario]['samples'] != len(rows):
            raise ValueError('PCA sample count mismatch')
        for i, row in enumerate(rows):
            if (int(row['pair_ordinal']) != i // 2 + 1 or
                row['tissue'] != ('Nonaffected' if i % 2 == 0 else 'Tumour') or
                not all(math.isfinite(float(row[k])) for k in ('PC1', 'PC2'))):
                raise ValueError('Invalid paired PCA row')
        ratios = summary['pca'][scenario]['explained_variance_ratio']
        if (len(ratios) != 2 or not all(math.isfinite(v) and 0 <= v <= 1 for v in ratios)
                or sum(ratios) > 1 + 1e-9):
            raise ValueError('Invalid PCA variance ratios')
    with (path / 'sample_reconciliation.csv').open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != ['SampleID', 'status']:
            raise ValueError('Unexpected reconciliation CSV schema')
        statuses = [row['status'] for row in reader]
    for status in ('matched', 'otu_only', 'metadata_only'):
        if statuses.count(status) != summary['samples'][status]:
            raise ValueError('Reconciliation count mismatch')
    if len(statuses) != sum(summary['samples'][s] for s in ('matched', 'otu_only', 'metadata_only')):
        raise ValueError('Unexpected reconciliation rows')
    paired = json.loads((path / 'paired_descriptive.json').read_text(encoding='utf-8'))
    for rank in ('Family', 'Order'):
        if len(paired[rank]) != summary['aggregation'][rank]['categories']:
            raise ValueError('Paired summary category mismatch')
        if any(sum(row[k] for k in ('positive_pairs','negative_pairs','zero_difference_pairs')) != pairs
               for row in paired[rank]):
            raise ValueError('Paired summary direction count mismatch')
    return len(FIGURES)


def compare_runs(first, second):
    manifests = []
    for path in (Path(first), Path(second)):
        if (path / 'INCOMPLETE_RUN.txt').exists():
            raise ValueError('Incomplete run')
        m = json.loads((path / 'run_manifest.json').read_text(encoding='utf-8'))
        if m['status'] != 'REVIEW':
            raise ValueError('Unexpected disposition')
        actual_names = {p.name for p in path.iterdir() if p.is_file()} - {'run_manifest.json'}
        if actual_names != set(m['output_sha256']):
            raise ValueError('Output inventory mismatch')
        for name, digest in m['output_sha256'].items():
            if Path(name).name != name or hashlib.sha256((path / name).read_bytes()).hexdigest() != digest:
                raise ValueError('Output checksum mismatch')
        manifests.append(m)
    a, b = manifests
    for key in ('python', 'numpy', 'platform', 'input_sha256', 'source_sha256',
                'thread_settings', 'deterministic_outputs'):
        if a[key] != b[key]:
            raise ValueError(f'Run metadata mismatch: {key}')
    names = a['deterministic_outputs']
    if not names or len(names) != len(set(names)):
        raise ValueError('Missing or duplicated deterministic outputs')
    for name in names:
        if a['output_sha256'][name] != b['output_sha256'][name]:
            raise ValueError(f'Reproducibility mismatch: {name}')
    return len(names)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first', type=Path)
    parser.add_argument('second', type=Path)
    args = parser.parse_args()
    count = compare_runs(args.first, args.second)
    figures = validate_pipeline_outputs(args.first)
    validate_pipeline_outputs(args.second)
    print(f'OUTPUT COMPLETENESS: PASS ({figures} SVG figures per run, paired CSV and summary checks)')
    print(f'REPEATED-RUN CHECK: PASS ({count} deterministic outputs, exact SHA-256 match)')
    print('DATA DISPOSITION: REVIEW')


if __name__ == '__main__':
    main()
