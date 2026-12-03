"""Exploratory scientific QC; no clinical claims or GxP release approval."""
import argparse
import csv
import hashlib
import json
import math
import statistics as stats
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from src.data_validation import FILES, ValidationError, audit, read_table


def load_complete_pairs(root):
    """Use explicit metadata keys; keep only complete, correctly labelled pairs."""
    oh, rows = read_table(root / FILES[0], ',')
    th, tax = read_table(root / FILES[1], ',')
    _, meta = read_table(root / FILES[2], '\t')
    sample_ids = oh[1:]
    sample_index = {sample: i for i, sample in enumerate(sample_ids)}
    grouped = defaultdict(dict)
    for sample, group, pair in meta:
        if sample in sample_index:
            grouped[pair][group] = sample
    complete = [p for p in sorted(grouped) if set(grouped[p]) == {'Healthy', 'Tumor'}]
    if not complete:
        raise ValidationError('No complete metadata pairs')
    ordered = [grouped[p][g] for p in complete for g in ('Healthy', 'Tumor')]
    cols = [sample_index[s] + 1 for s in ordered]
    matrix = [[int(row[j]) for row in rows] for j in cols]
    feature_ids = [r[0] for r in rows]
    annotations = {r[0]: dict(zip(th[1:], r[1:])) for r in tax}
    return matrix, feature_ids, annotations, len(complete)


def aggregate(matrix, features, annotations, rank):
    """Normalise missing labels before grouping and conserve each sample total."""
    if rank not in {'Family', 'Order'}:
        raise ValueError('Unsupported taxonomy rank')
    labels = []
    for f in features:
        label = annotations[f][rank].strip()
        labels.append('Unknown' if label in {'', rank[0].lower() + '__'} else label)
    names = sorted(set(labels))
    index = {name: i for i, name in enumerate(names)}
    result = []
    legacy_loss = 0
    for row in matrix:
        if len(row) != len(features):
            raise ValidationError('Feature dimension mismatch')
        grouped = [0] * len(names)
        for f, label, value in zip(features, labels, row):
            grouped[index[label]] += value
            if not annotations[f][rank].strip():
                legacy_loss += value
        if sum(grouped) != sum(row):
            raise ValidationError('Aggregation changed sample total')
        result.append(grouped)
    return names, result, legacy_loss


def paired_summary(names, matrix):
    """Descriptive within-pair differences in relative abundance, tumour minus normal."""
    if not matrix or len(matrix) % 2:
        raise ValidationError('Expected an even number of ordered samples')
    relative = [[v / sum(row) for v in row] for row in matrix]
    results = []
    for i, name in enumerate(names):
        diffs = [relative[j + 1][i] - relative[j][i] for j in range(0, len(relative), 2)]
        results.append({'taxon': name, 'mean_difference': stats.mean(diffs),
                        'median_difference': stats.median(diffs),
                        'positive_pairs': sum(d > 0 for d in diffs),
                        'negative_pairs': sum(d < 0 for d in diffs),
                        'zero_difference_pairs': sum(d == 0 for d in diffs)})
    return results


def clr(matrix, epsilon, min_prevalence=0.0, drop_all_zero=False):
    if epsilon <= 0 or not math.isfinite(epsilon) or not 0 <= min_prevalence <= 1:
        raise ValueError('Invalid zero replacement or prevalence')
    n, d = len(matrix), len(matrix[0])
    prevalence = [sum(row[j] > 0 for row in matrix) / n for j in range(d)]
    keep = [j for j, p in enumerate(prevalence)
            if p >= min_prevalence and (not drop_all_zero or p > 0)]
    if len(keep) < 2:
        raise ValidationError('Fewer than two features after filtering')
    if any(not any(row[j] > 0 for j in keep) for row in matrix):
        raise ValidationError('Filtering removed all positive counts in a sample')
    transformed = []
    for row in matrix:
        log = [math.log(row[j] if row[j] else epsilon) for j in keep]
        mean = stats.mean(log)
        transformed.append([x - mean for x in log])
    return transformed, len(keep)


def distances(matrix):
    all_dist, paired = [], []
    for i in range(len(matrix)):
        for j in range(i + 1, len(matrix)):
            value = math.dist(matrix[i], matrix[j])
            all_dist.append(value)
            if i % 2 == 0 and j == i + 1:
                paired.append(value)
    return all_dist, paired


def sensitivity(matrix):
    specs = [('legacy', 1e-6, 0.0, False), ('zero_0.5', .5, 0.0, False),
             ('zero_1', 1., 0.0, False), ('drop_all_zero', .5, 0.0, True),
             ('prevalence_5pct', .5, .05, True)]
    result, reference = [], None
    for name, epsilon, prevalence, drop in specs:
        try:
            transformed, nfeatures = clr(matrix, epsilon, prevalence, drop)
        except ValidationError as exc:
            result.append({'scenario': name, 'status': 'NOT_EVALUABLE', 'reason': str(exc)})
            continue
        d, paired = distances(transformed)
        if reference is None:
            if name != 'legacy':
                raise ValidationError('Legacy reference could not be calculated')
            reference = d
        try:
            corr = stats.correlation(reference, d)
        except stats.StatisticsError:
            corr = None
        result.append({'scenario': name, 'status': 'EVALUATED', 'zero_replacement': epsilon,
                       'min_prevalence': prevalence, 'drop_all_zero': drop, 'features': nfeatures,
                       'mean_distance': stats.mean(d), 'mean_within_pair_distance': stats.mean(paired),
                       'distance_pearson_vs_legacy': corr})
    return result


def scientific_audit(root):
    root = Path(root)
    input_report, _ = audit(root)
    matrix, features, annotations, n_pairs = load_complete_pairs(root)
    total = sum(map(sum, matrix))
    if n_pairs != input_report['samples']['complete_pairs']:
        raise ValidationError('Pair reconciliation does not match input QC')
    if n_pairs * 2 == input_report['samples']['matched'] and total != input_report['counts']['matched_total']:
        raise ValidationError('Matched count totals do not reconcile')
    report = {'status': 'REVIEW', 'scope': 'Exploratory QC only; provenance remains open',
              'generated_utc': datetime.now(timezone.utc).isoformat(),
              'python_version': sys.version.split()[0], 'input_sha256': input_report['sha256'],
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'sample_reconciliation': input_report['samples'], 'complete_pairs_analysed': n_pairs,
              'samples_excluded_for_incomplete_pairs': input_report['samples']['matched'] - n_pairs * 2,
              'counts_before_aggregation': total, 'aggregation': {}, 'sensitivity': sensitivity(matrix)}
    paired_results = {}
    for rank in ('Family', 'Order'):
        names, aggregated, loss = aggregate(matrix, features, annotations, rank)
        after = sum(map(sum, aggregated))
        report['aggregation'][rank] = {'legacy_counts_at_risk': loss, 'corrected_counts': after,
                                      'unexplained_loss': total - after, 'sample_totals_preserved': True,
                                      'categories': len(names)}
        paired_results[rank] = paired_summary(names, aggregated)
    return report, paired_results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--allow-review', action='store_true', help='Explicitly authorise exploratory review only')
    args = parser.parse_args()
    if not args.allow_review:
        parser.error('Inputs remain under REVIEW; use --allow-review for exploratory QC only')
    try:
        report, paired = scientific_audit(args.root)
        args.output_dir.mkdir(parents=True, exist_ok=False)
        for filename, payload in [('scientific_qc.json', report), ('paired_descriptive.json', paired)]:
            (args.output_dir / filename).write_text(json.dumps(payload, indent=2, allow_nan=False) + '\n', encoding='utf-8')
        print(json.dumps(report, indent=2, allow_nan=False))
        return 2
    except (OSError, ValueError, csv.Error) as exc:
        print(json.dumps({'status': 'FAIL', 'reason': str(exc)}), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
