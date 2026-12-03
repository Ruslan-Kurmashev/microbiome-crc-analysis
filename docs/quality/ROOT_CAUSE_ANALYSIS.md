# Root cause analysis

**Version:** 1.0 draft for owner review • **Date:** 3 December 2026 • **Scope:** academic exploratory workflow

No regulated-system qualification, independent audit, signed approval or clinical validation is claimed. This is retrospective, AI-assisted quality-improvement documentation, not contemporaneous industrial QA records. Repository owner review is pending.

## Method and evidence

Code-path analysis of the [historical notebook](../../microbiome_crc_analysis.ipynb) at baseline commit `18f8f69a494d700185aa2cfe1ca6a53903d62e73`, independent input inspection, and CI verification. Cell indices are zero-based. Confirmed direct software mechanisms are separated from inferred process gaps. No operator motives, organisational root causes or historical events are assumed.

### CAPA-01 — Silent sample exclusion

**Observed mechanism / evidence:** Historical notebook cells 5, 9 and 10 use an inner join without an unmatched-ID report.

**Correction:** Reconcile identifiers and report all unmatched rows; use complete pairs only for exploratory analysis.

**Remaining uncertainty:** Upstream exclusion rationale and potential selection bias remain unresolved (CAPA-07).

### CAPA-02 — Unintended count loss

**Observed mechanism / evidence:** Cell 3 groups by rank before normalising null labels; pandas drops null group keys by default.

**Correction:** Map missing and rank-only taxonomy labels to Unknown before aggregation.

**Remaining uncertainty:** Unknown is an annotation category, not an inferred taxon; exact taxonomy provenance open.

### CAPA-03 — Pairing omitted

**Observed mechanism / evidence:** Cells 5, 9 and 10 select SampleID and Var only, dropping ControlVar.

**Correction:** Retain ControlVar in pair reconciliation and use tumour-minus-nonaffected within-pair summaries; correct tissue terminology.

**Remaining uncertainty:** Descriptive scope only; formal paired inference not performed.

### CAPA-04 — Unexamined zero-handling sensitivity

**Observed mechanism / evidence:** Cell 10 hard-codes 1e-6 replacement without alternative scenarios.

**Correction:** Compare five declared CLR preprocessing scenarios and PCA/distance summaries.

**Remaining uncertainty:** Optimal biological zero treatment and independent validation not established.

### CAPA-05 — Input integrity controls absent

**Observed mechanism / evidence:** Historical notebook reads files directly with limited shape checking; no baseline SHA-256 or explicit schema gate.

**Correction:** Record input hashes and validate delimiters, dimensions, IDs, numeric values and sample totals.

**Remaining uncertainty:** Hashes identify repository inputs, not original sequencing data or authenticity.

### CAPA-06 — Uncontrolled software environment and repeatability

**Observed mechanism / evidence:** Unpinned historical requirements and inconsistent documented Python versions; no automated rerun.

**Correction:** Separate version-pinned Python 3.12.3/NumPy 2.2.6 pipeline and manifest; run in CI twice.

**Remaining uncertainty:** Same-environment evidence only; OS image, wheel hashes and cross-platform equality not locked.

### CAPA-07 — Incomplete source lineage and redistribution authority

**Observed mechanism / evidence:** Original project does not record exact upstream OTU/taxonomy files, transformations or data-use terms. Historical acquisition process unknown.

**Correction:** Compare local metadata and sample IDs with MLRepo Kostic dataset; record partial matches and unresolved origin.

**Remaining uncertainty:** Exact lineage and rights not established; pre-existing public inputs also require owner review; no new sample-level derivatives released.

### CAPA-08 — Potentially misleading visual interpretation

**Observed mechanism / evidence:** Cell 9 stacks Healthy and Tumor on top of each other for each selected Order; original PCA does not display pairing.

**Correction:** Generate separate composition bars per tissue and paired PCA/difference plots with neutral labels.

**Remaining uncertainty:** Nine SVGs passed structural checks; actual figure appearance and interpretation not reviewed.

A missing historical control is a documented gap, not proof of misconduct or of incorrect biological conclusions. See [CAPA register](CAPA_REGISTER.csv) and [baseline inspection](../../reports/baseline_qc.json).
