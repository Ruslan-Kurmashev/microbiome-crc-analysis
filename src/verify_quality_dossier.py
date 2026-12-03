"""Check documentation structure and traceability, not scientific or GxP approval."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUALITY = ROOT / 'docs' / 'quality'


def read_rows(directory, name):
    with (directory / name).open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    if not rows or any(None in r or any(not v for v in r.values()) for r in rows):
        raise ValueError(f'Empty or malformed rows: {name}')
    if len({r['id'] for r in rows}) != len(rows):
        raise ValueError(f'Duplicate IDs: {name}')
    return rows


def verify_dossier(root=ROOT):
    root = Path(root)
    directory = root / 'docs' / 'quality'
    cases = read_rows(directory, 'CAPA_REGISTER.csv')
    risks = read_rows(directory, 'FMEA_REGISTER.csv')
    requirements = read_rows(directory, 'TRACEABILITY_MATRIX.csv')
    ids = {c['id'] for c in cases}
    status = {c['id']: c['status'] for c in cases}
    if not set(status.values()) <= {'OPEN', 'PARTIAL', 'TECHNICALLY_VERIFIED'}:
        raise ValueError('Unsupported or prematurely closed CAPA')
    for c in cases:
        for path in c['evidence'].split('; '):
            if not (root / path).is_file():
                raise ValueError(f'Missing evidence: {path}')
    if {r['capa'] for r in risks} != ids or {r['capa'] for r in requirements} != ids:
        raise ValueError('CAPA coverage mismatch')
    for r in risks:
        initial = [int(r[k]) for k in ('s','o','d')]
        residual = [int(r[k]) for k in ('rs','ro','rd')]
        if any(v not in (1,2,3) for v in initial + residual):
            raise ValueError('FMEA score out of range')
        if initial[0] != residual[0]:
            raise ValueError('Severity unexpectedly changed')
        if initial[0]*initial[1]*initial[2] != int(r['rpn']) or residual[0]*residual[1]*residual[2] != int(r['residual_rpn']):
            raise ValueError('FMEA arithmetic mismatch')
        if r['disposition'] not in {'OPEN_GATE','MONITOR'}:
            raise ValueError('Unexpected risk disposition')
        if status[r['capa']] in {'OPEN','PARTIAL'} and r['disposition'] != 'OPEN_GATE':
            raise ValueError('Unresolved CAPA lost its release gate')
    for r in requirements:
        for field in ('implementation','evidence'):
            if not (root / r[field]).is_file():
                raise ValueError(f'Missing {field}: {r[field]}')
        if r['test'] != 'MANUAL' and not (root / r['test']).is_file():
            raise ValueError('Missing test reference')
        if r['status'] not in {'OPEN','PASS'} or (r['test'] == 'MANUAL' and r['status'] != 'OPEN'):
            raise ValueError('Unverified manual requirement cannot pass')
    open_ids = {r['capa'] for r in requirements if r['status'] == 'OPEN'}
    if open_ids != {c['id'] for c in cases if c['status'] in {'PARTIAL','OPEN'}}:
        raise ValueError('Open requirements and CAPA states disagree')
    return len(cases), len(risks), len(requirements), len(open_ids)


if __name__ == '__main__':
    c, r, q, gates = verify_dossier()
    print(f'QUALITY DOSSIER CONSISTENCY: PASS ({c} CAPA, {r} risks, {q} requirements, {gates} open CAPA gates)')
    print('Document consistency only; no independent audit or release approval.')
