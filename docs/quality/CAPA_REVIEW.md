# CAPA register and review rules

**Version:** 1.0 draft for owner review • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

No regulated-system qualification, independent audit, signed approval or clinical validation is claimed. This is retrospective, AI-assisted quality-improvement documentation, not contemporaneous industrial QA records. Repository owner review is pending.

The [machine-readable register](CAPA_REGISTER.csv) records the observed issue, direct cause, correction, prevention, acceptance criterion, evidence, status and remaining uncertainty. These are portfolio CAPA-style records, not company deviation records.

| ID | Issue | Status | Effectiveness criterion |
| --- | --- | --- | --- |
| CAPA-01 | Silent sample exclusion | PARTIAL | 190 count columns; 172 matched; 18 OTU-only; 0 metadata-only. No silent exclusion. |
| CAPA-02 | Unintended count loss | TECHNICALLY_VERIFIED | 794081 matched counts at Family and Order; zero unexplained loss in every sample. |
| CAPA-03 | Pairing omitted | TECHNICALLY_VERIFIED | 86 complete pairs, 172 observations; each taxon direction count sums to 86. |
| CAPA-04 | Unexamined zero-handling sensitivity | PARTIAL | All five scenarios evaluable on baseline; distance correlations and retained features match reference within 1e-9. |
| CAPA-05 | Input integrity controls absent | TECHNICALLY_VERIFIED | Three baseline hashes verified and invalid synthetic input scenarios rejected. |
| CAPA-06 | Uncontrolled software environment and repeatability | TECHNICALLY_VERIFIED | 24/24 unit tests at Phase 3; two full runs; 17 deterministic outputs match SHA-256. |
| CAPA-07 | Incomplete source lineage and redistribution authority | OPEN | Document exact upstream inputs, transformation history, sample exclusion rationale and applicable data-use permission; owner review required. |
| CAPA-08 | Potentially misleading visual interpretation | PARTIAL | Nine parseable SVGs per run, expected paired coordinates and visual review signed off. |

TECHNICALLY_VERIFIED means the technical correction and immediate verification succeeded within the stated scope; it is not formal closure. PARTIAL means a control is implemented but a scientific/manual acceptance criterion remains open. OPEN means the gate is unresolved. No item is signed closed. No empirical recurrence rate or long-term effectiveness is claimed.

## Follow-up and ownership

Repository owner: review proposed records, verify remaining actions and record actual approval/date only after review. Recheck after changes to inputs, pipeline, dependencies or scientific scope. Do not silently regenerate fingerprints or promote data from REVIEW to PASS. Long-term effectiveness requires future change-triggered regression evidence and review of recurrent failures. The 3 December CI records demonstrate immediate effectiveness only.
