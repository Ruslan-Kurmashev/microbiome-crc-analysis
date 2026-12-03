"""Check exact repeated-run output and all recorded file fingerprints."""
import argparse
import hashlib
import json
from pathlib import Path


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
    print(f'REPEATED-RUN CHECK: PASS ({count} deterministic outputs, exact SHA-256 match)')
    print('DATA DISPOSITION: REVIEW')


if __name__ == '__main__':
    main()
