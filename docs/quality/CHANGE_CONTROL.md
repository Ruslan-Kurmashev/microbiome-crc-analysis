# Change control register

**Version:** 1.0 draft for owner review • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

No regulated-system qualification, independent audit, signed approval or clinical validation is claimed. This is retrospective, AI-assisted quality-improvement documentation, not contemporaneous industrial QA records. Repository owner review is pending.

Baseline: [`18f8f69`](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/18f8f69a494d700185aa2cfe1ca6a53903d62e73). Historical inputs and notebook retained. The register is a retrospective summary of repository history, not formal pre-authorisation.

| Change | Representative commit | Scope | Evidence | Approval |
| --- | --- | --- | --- | --- |
| CC-01 | [a606414](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/a606414ec6e4dfb3543aeaf0dcaf5a6e1ceab194) | Input validation and provenance review | Phase 1 record; CAPA-01/05/07 | Pending owner review |
| CC-02 | [b165275](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/b1652756c7536f9faa8b7e44acf21eaea7b6ee82) | Pair-aware QC, aggregation and sensitivity | Phase 2 record; CAPA-02/03/04 | Pending owner review |
| CC-03 | [450c9f6](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/450c9f6cb187158a37f0ea572c8a90bdfdb674e1) | Independent numerical regression and CI | CI 47114826271 | Pending owner review |
| CC-04 | [e64e660](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/e64e6604f992fcc8f07ac0d4570922058e297c22) | Pinned pipeline and output validation | CI 47116463957; CAPA-06/08 | Pending owner review |
| CC-05 | [fffdd39](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/commit/fffdd39783ed4427eb9057e289e2b83c57a67e96) | RCA, CAPA, risk, traceability and documentation consistency checks | [CI 47117551337](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47117551337): PASS; [verification record](../../reports/phase4_verification.md) | Pending owner review |

Future changes: record scope, rationale, impacted controls/risks, expected checks, actual CI evidence, remaining risks and approval. Do not merge a change merely because CI passes. Roll back via a reviewed revert if necessary, not by rewriting baseline history. Reference: [ICH Q10 Pharmaceutical quality system](https://www.ema.europa.eu/en/scientific-guidelines/ich-q10-pharmaceutical-quality-system) as a contextual learning reference.
