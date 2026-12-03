# Phase 1 verification record

Date: 3 December 2026

## Code tested

Initial QA commit: `a606414ec6e4dfb3543aeaf0dcaf5a6e1ceab194`. The following local source copies were verified with `git hash-object` against the exact GitHub blob identifiers before execution:

| File | Git blob SHA |
| --- | --- |
| src/data_validation.py | ab72395df8d73eeabf3ca50de7b4b443ec39f3f0 |
| tests/test_data_validation.py | 7723a9c31c84078b79150ae2ec71e21c5eb43d93 |

Environment: Python 3.13.5; standard library.

Command: `python -m unittest discover -s tests -v`

Result: **9 passed, 0 failed** on synthetic test fixtures.

| Scenario | Result |
| --- | --- |
| Reconciliation and counts at risk of exclusion | Pass |
| Checksum mismatch | Pass |
| Duplicate sample ID | Pass |
| Duplicate metadata ID | Pass |
| Negative count | Pass |
| Taxonomy mismatch | Pass |
| Invalid pair | Pass |
| Zero-total sample | Pass |
| Incomplete pair after matching | Pass |

Additional manual CLI checks using synthetic inputs:
- REVIEW exit 2 and creation of JSON plus reconciliation CSV: passed.
- Existing report directory not overwritten, exit 1: passed.
- Modified input rejected, exit 1: passed.

## Actual dataset review

The three actual historical input files were independently inspected programmatically through GitHub. See `baseline_qc.json` for aggregate findings. This was not a Python validator execution. The SHA-256 manifest was generated from the baseline file content returned by GitHub; hashing implementation was checked against a standard SHA-256 test vector. The actual checkout bytes still need to be verified using the committed Python validator.

## Open verification actions

- Execute the validator against a checkout of the actual QA branch, confirm exit 2 and compare all aggregate metrics to `baseline_qc.json`.
- Retain the sample reconciliation CSV privately; do not commit it without confirmed data-use permission.
- Review provenance, justify sample exclusions, correct aggregation and assess sensitivity before endorsing the revised scientific workflow.
- Fully rerun the scientific notebook in a pinned environment after phase 2/3 work.

No GxP validation, formal release approval or full notebook reproducibility is claimed.
