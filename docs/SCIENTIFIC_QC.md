# Phase 2 - Scientific quality control

Status: REVIEW. The historical notebook is preserved. The new standard-library module is an exploratory quality-control workflow, not a validated diagnostic tool or GxP system.

## Corrections

1. Reconcile all sample identifiers and preserve the ControlVar pairing key. Use complete pairs only, sorted by pair key and ordered nonaffected tissue (historical Healthy label) then tumour (Tumor). Retain unmatched-count and incomplete-pair counts in the QC report. Exclusion is a reproducible analysis policy, not proof that the upstream exclusions were justified.
2. Normalise blank taxonomy and rank-only placeholders to Unknown before grouping. Test count conservation separately for every sample. Unknown is a reporting category, not a biological taxon. No new taxonomy assignments are inferred.
3. Compute paired descriptive differences (tumour minus nonaffected relative abundance), with mean, median and direction counts. These are exploratory compositional summaries; no independent-sample test, inferential p-values, biomarker claims, or causal interpretation.
4. Calculate CLR and Euclidean (Aitchison) distance for five predefined preprocessing scenarios. Replace zeros only with 1e-6 (historical), 0.5 or 1. Compare 0.5 with all-zero features removed and with a 5% minimum prevalence filter. Positive counts are unchanged. Report retained features, mean distance, mean within-pair distance and Pearson correlation of the upper-triangle distance vector against the historical scenario. Pearson is descriptive; absolute distances across different feature dimensions are not directly comparable. None of these alternatives is endorsed as the optimal biological zero-handling method. Multiplicative replacement and model-based methods remain future work.

## Run

From the repository root using Python 3.10+:

    python -m unittest discover -s tests -v
    python -m src.scientific_qc --allow-review --output-dir qc_output/phase2_run_001

Exit 2 is expected and intentionally means REVIEW, not PASS. Exit 1 indicates an execution/validation failure. The explicit --allow-review flag authorises exploratory calculation only. Outputs stay in the ignored local folder; do not commit individual results or new data derivatives while data-use terms remain unresolved.

The source hashes, input fingerprints and UTC run time are recorded in the aggregate output. The original notebook, figures and dependencies are unchanged; PCA rerun and pinned analysis environment remain separate work.

## Verification evidence

[GitHub Actions run 47114826271](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47114826271) confirmed all 16 unit tests and the real-input regression on the committed implementation. The full scientific notebook has not yet been rerun. See [change and verification record](../reports/phase2_change_record.md).
