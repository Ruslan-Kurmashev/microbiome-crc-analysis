"""Run a real-input regression against independently calculated aggregate references."""
import json
import math
from pathlib import Path
from src.data_validation import audit
from src.scientific_qc import scientific_audit

ROOT = Path(__file__).resolve().parents[1]


def verify(actual, expected, path):
    if isinstance(expected, dict):
        for key, value in expected.items():
            verify(actual[key], value, f'{path}.{key}')
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise AssertionError(f'{path}: wrong length')
        for i, value in enumerate(expected):
            verify(actual[i], value, f'{path}[{i}]')
    elif isinstance(expected, float):
        if not math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9):
            raise AssertionError(f'{path}: numerical mismatch')
    elif actual != expected:
        raise AssertionError(f'{path}: expected {expected!r}, received {actual!r}')


def main():
    expected_input = json.loads((ROOT / 'reports/baseline_qc.json').read_text())
    expected_science = json.loads((ROOT / 'reports/phase2_independent_reference.json').read_text())
    input_result, _ = audit(ROOT)
    for field in ('status', 'baseline_commit', 'samples', 'counts', 'taxonomy'):
        verify(input_result[field], expected_input[field], 'input.' + field)
    science, paired = scientific_audit(ROOT)
    for field in ('complete_pairs_analysed', 'counts_before_aggregation', 'aggregation', 'sensitivity'):
        verify(science[field], expected_science[field], 'science.' + field)
    verify(science['status'], 'REVIEW', 'science.status')
    for rank, rows in paired.items():
        verify(len(rows), science['aggregation'][rank]['categories'], rank + '.categories')
        for row in rows:
            verify(sum(row[k] for k in ('positive_pairs', 'negative_pairs', 'zero_difference_pairs')),
                   science['complete_pairs_analysed'], rank + '.paired_direction_count')
    # Aggregate control outcomes only. Do not publish identifiers or new data derivatives.
    print('REAL-INPUT REGRESSION: PASS (numerical and structural checks)')
    print('DATA DISPOSITION: REVIEW (provenance and scientific release unresolved)')
    print(json.dumps({k: science[k] for k in ('complete_pairs_analysed', 'counts_before_aggregation', 'aggregation', 'sensitivity')}, indent=2))


if __name__ == '__main__':
    main()
