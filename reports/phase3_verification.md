# Phase 3 — Verification record

Date: 3 December 2026.

Verified implementation commit: `e64e6604f992fcc8f07ac0d4570922058e297c22`.
[GitHub Actions run 47116463957](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47116463957).
The job log and step outcomes were inspected. Ubuntu 24.04, Python 3.12.3, NumPy 2.2.6; single-thread numerical-library settings.

| Control | Observed result |
| --- | --- |
| Synthetic unit tests | 24/24 passed |
| Actual-input regression | PASS |
| Complete paired samples | 86 pairs (172 samples) |
| Count conservation | 794081 counts at Family and Order; no unexplained loss |
| Exploratory workflow execution | Two successful runs, both disposition REVIEW |
| Output completeness | PASS: nine valid SVGs per run; paired CSV structure and summary checks |
| Repeated execution | PASS: 17 deterministic files matched exactly by SHA-256 |
| Privacy | Derived files removed from CI workspace; no artifact upload |

## PCA results

The following aggregate explained variance ratios were observed in the initial successful Phase 3 run ([47116178589](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47116178589)). The subsequent strengthened CI run passed the completeness and repeat-run checks.

| Scenario | Retained OTUs | PC1 | PC2 |
| --- | ---: | ---: | ---: |
| legacy | 980 | 0.0866933282 | 0.0411898237 |
| zero_0.5 | 980 | 0.1244910287 | 0.0554260251 |
| zero_1 | 980 | 0.1270034127 | 0.0569993088 |
| drop_all_zero | 943 | 0.1239541942 | 0.0554703375 |
| prevalence_5pct | 404 | 0.1100088718 | 0.0597948667 |

PCA variance and Aitchison geometry are sensitive to preprocessing choices. These values do not establish which scenario is biologically optimal or demonstrate diagnostic performance.

## Limits

- Exact input lineage, upstream exclusion rationale and redistribution permission remain unresolved.
- The original historical notebook has not been rerun; the new workflow is a separate exploratory implementation.
- Figures were generated and XML structure verified automatically; visual inspection of the actual sample-level figures is still required locally.
- Repeated-run equality was verified in the same pinned Python/NumPy CI environment, not across platforms. Operating-system image, numerical libraries and distribution wheel hashes are not fully locked.
- The two time-stamped QC reports and run manifest are not expected to be byte-identical.
- These results are technical verification of an academic workflow, not a GxP compliance assessment, scientific release approval or clinical validation.

Technical verification: PASS. Data disposition: REVIEW.
