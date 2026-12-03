# Retrospective verification protocol and effectiveness review

**Version:** 1.0 draft for owner review • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

No regulated-system qualification, independent audit, signed approval or clinical validation is claimed. This is retrospective, AI-assisted quality-improvement documentation, not contemporaneous industrial QA records. Repository owner review is pending.

This protocol consolidates criteria already implemented and tested in earlier phases. It is not presented as a prospectively approved validation protocol. The [traceability matrix](TRACEABILITY_MATRIX.csv) is the authoritative control-to-evidence map.

## Repeatable procedure

1. Checkout the exact revision and verify the three baseline input SHA-256 hashes. Do not replace the historical notebook or input files.
2. Use Python 3.12.3, NumPy 2.2.6 and single-thread BLAS environment as documented in [REPRODUCIBILITY.md](../REPRODUCIBILITY.md).
3. Run unit tests and `python -m src.verify_baseline`; fail on any discrepancy.
4. Execute the pipeline twice in new local `qc_output/` directories with explicit `--allow-review`; expected exit 2, not release approval. Compare with `python -m src.verify_reproducibility`.
5. Require all output files and valid paired rows, all nine parseable SVGs, and exact SHA-256 equality for 17 deterministic files. Date-bearing reports are intentionally excluded from equality.
6. Review actual figures locally and resolve scientific/provenance gates before release. Never upload sample-level outputs to public CI artifacts.

## Observed immediate effectiveness

| Control | Observed result | Scope |
| --- | --- | --- |
| Input integrity | PASS | Three hashes, actual dataset structural and numerical regression |
| Aggregation | PASS | Family 50205 and Order 2226 previously omitted counts recovered; 794081 conserved at each rank |
| Pair reconciliation | PASS | 86 complete pairs; 18 unmatched samples reported, not justified |
| Sensitivity | PASS | Five evaluated scenarios; not optimal-method selection |
| Repeatability | PASS | 24/24 Phase 3 tests, two executions and 17 identical files in same environment |
| Figure completeness | PASS (structural) | 9 SVGs per run, paired CSV validation; visual review OPEN |

Verified implementation: `e64e6604f992fcc8f07ac0d4570922058e297c22`. [CI run 47116463957](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47116463957). [Phase 3 record](../../reports/phase3_verification.md). Long-term effectiveness: not yet evaluated; rerun after changes and review repeat failures. Owner approval: pending.
