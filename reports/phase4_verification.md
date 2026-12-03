# Phase 4 — Quality dossier verification

Date: 3 December 2026.

Verified commit: `fffdd39783ed4427eb9057e289e2b83c57a67e96`. [CI run 47117551337](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47117551337). Job 144292493058 completed successfully; step outcomes and log inspected.

| Verification | Observed result |
| --- | --- |
| Synthetic tests | 24/24 passed |
| Dossier consistency | PASS: 8 CAPA, 8 risks, 12 requirements, 4 open CAPA gates |
| Actual-input regression | PASS |
| Full pipeline | Two successful runs, both data disposition REVIEW |
| Output completeness | PASS: 9 valid SVGs per run, paired CSV and summary checks |
| Repeatability | PASS: 17 deterministic outputs matched SHA-256 exactly |

The new documentation check verifies CSV structure, IDs, CAPA coverage, linked file existence, FMEA arithmetic, consistency of open requirements and release gates. It does not evaluate the scientific adequacy of the risk estimates, attest regulatory compliance, replace human review, or grant release approval. No manual gate was declared passed. Phase 4 documents are retrospective and AI-assisted; owner review remains pending.

No new sample-level derivatives were uploaded. Source-lineage and redistribution, exclusion rationale, scientific preprocessing justification and actual visual review remain open. No formal closure is claimed. Technical verification PASS for the tested commit; data disposition REVIEW; scientific release not approved.
