# Final quality assessment - draft for owner review

**Version:** 1.0 draft for owner review • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

No regulated-system qualification, independent audit, signed approval or clinical validation is claimed. This is retrospective, AI-assisted quality-improvement documentation, not contemporaneous industrial QA records. Repository owner review is pending.

## Decision

**Technical verification: PASS for the Phase 4 tested revision. Data disposition: REVIEW. Scientific release: NOT APPROVED.** This report documents technical improvement in an existing academic project, not certified quality-system compliance. Phase 3 technical evidence relates to the exact verified commit `e64e6604f992fcc8f07ac0d4570922058e297c22` and [CI run 47116463957](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47116463957).

| Metric | Historical | New verified workflow |
| --- | --- | --- |
| Sample reconciliation | 190 input columns; inner join silently retained 172 | 190 reconciled; 172 matched, 18 unmatched explicitly reported |
| Family count loss | 50205 of 794081 matched counts (6.32%) | 0 unexplained loss; every sample conserved |
| Order count loss | 2226 of 794081 matched counts (0.28%) | 0 unexplained loss; every sample conserved |
| Paired structure | ControlVar omitted | 86 complete pairs; paired descriptive summaries |
| Zero-handling sensitivity | One parameter | Five scenarios; biological optimum not selected |
| Tests | No automated tests in baseline | 24/24 Phase 3 tests; actual-input regression |
| Repeatability | No verification record | Two runs; 17 deterministic output hashes match |
| Figures | Historical exploratory plots | 9 valid SVGs per run; visual inspection pending |

## Required decisions before scientific release

- Exact OTU/taxonomy lineage and applicable rights, including review of existing public inputs. Metadata provenance alone is insufficient.
- Rationale for 18 unmatched samples and assessment of selection bias.
- Justified preprocessing and appropriate scientific scope; formal inference and external validation only if warranted.
- Visual review of actual figures, documented owner approval and follow-up effectiveness review.

## Portfolio and authorship

The original analysis is the owner's historical academic project. Modernisation and documentation were developed with AI assistance in conversation, with programmatic and CI verification. No independent professional audit, employer CAPA experience or formal regulated validation is asserted. The owner should review and understand the code and methods before describing personal contributions. No signatures are represented. This report is not permission to redistribute inputs or derived sample-level data.

See the [quality documentation index](../docs/quality/README.md).

## Phase 4 verification

The complete existing pipeline and new dossier consistency check passed on commit `fffdd39783ed4427eb9057e289e2b83c57a67e96` in [CI run 47117551337](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47117551337). See [Phase 4 record](phase4_verification.md). This does not resolve any manual release gate or signify formal risk acceptance.
