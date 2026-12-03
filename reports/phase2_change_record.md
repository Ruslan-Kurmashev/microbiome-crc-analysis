# Change and verification record — Phase 2

Date: 3 December 2026.

## Changes and rationale

| Issue | Root cause in historical workflow | Correction | Verification criterion |
| --- | --- | --- | --- |
| Silent sample exclusion | Inner join with incomplete task metadata | Explicit ID reconciliation and complete-pair policy | 190 count columns, 172 matched, 18 unmatched, 86 complete pairs; exclusions remain under review |
| Counts lost at aggregation | Null taxonomy group keys dropped before relabelling | Map blank and rank-only labels to Unknown before grouping | Every sample total unchanged at Family and Order |
| Pairing not used | ControlVar discarded | Reconcile by ControlVar and calculate within-pair differences | Each reported taxon has 86 paired directions in total |
| Zero replacement sensitivity unexamined | Single fixed epsilon | Five declared CLR scenarios | Compare feature counts and distance summaries to independently computed reference |

## Verified local tests

Python 3.13.5: 16/16 synthetic tests passed (9 Phase 1, 7 Phase 2). The committed code and tests were checked against the tested local Git blob hashes.

- scientific_qc.py: 8ee18eed6834fc153785866fe416d6898f4cbef4
- test_scientific_qc.py: 5df3caf2d4af295ce441c4644256f89c6d7d96d2

Independent real-input calculation (JavaScript) is saved in phase2_independent_reference.json. Family and Order conserve all 794081 matched counts, with per-sample conservation checked. The Python real-input regression script compares these independently computed references and the Phase 1 baseline. The committed Python code subsequently reproduced these aggregate results in CI, as documented below.

## Real-input verification completed on 3 December 2026

[GitHub Actions run 47114826271](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47114826271) executed commit `450c9f6cb187158a37f0ea572c8a90bdfdb674e1` on Ubuntu 24.04 with Python 3.12.3. All 16 synthetic tests passed and the real-input regression step passed. The committed Python validator verified baseline SHA-256 fingerprints and reproduced the independent input and scientific QC aggregates, including 86 complete pairs, 794081 counts at both taxonomy ranks with no unexplained loss, per-sample count conservation, and all five distance sensitivity summaries (numerical tolerance 1e-9). Paired direction counts reconciled to the number of complete pairs. No sample-level output was published.

**Technical checks: PASS. Data disposition: REVIEW.** Source lineage, data-use rights, upstream exclusion rationale and biological interpretation remain open. The old notebook and its figures were not rerun. A runner warning notes that the pinned checkout action targets Node.js 20 and was executed using Node.js 24; checkout succeeded. Review the action pin during CI maintenance.

## Open items

- Source lineage and redistribution terms for exact OTU/taxonomy input files.
- Rationale for upstream sample exclusions and scientific interpretation of the pair-based cohort.
- Zero-handling model selection, formal paired inferential methods, and independent validation if scientific claims are proposed.
- Corrected PCA and figures; historical notebook intentionally not overwritten.
- Pinned scientific environment and full end-to-end rerun.
- Final review of corrective/preventive actions and documented release decision.

No regulated-system compliance or diagnostic validity is asserted. Do not merge solely because synthetic unit tests or aggregate regressions pass.
