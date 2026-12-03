# Microbiome CRC Analysis

This exploratory computational biology project examines microbiome composition in colorectal cancer (CRC) using OTU counts, taxonomic annotations and paired colon-biopsy task metadata. The metadata match the Kostic 2012 MLRepo task, which distinguishes tumour tissue from adjacent nonaffected tissue rather than independent healthy and cancer cohorts. The exact upstream count and taxonomy processing history remains open. The historical notebook is retained unchanged for traceability.

## Quality improvement - Phase 1 (under review)

The input-integrity layer checks file fingerprints, data schemas, identifiers, count values, sample reconciliation and pairing. It also reports taxonomy completeness and all-zero features. This is an academic QA exercise, not GxP certification.

- [Data provenance](docs/DATA_PROVENANCE.md)
- [Quality control plan and run instructions](docs/QUALITY_CONTROL_PLAN.md)
- [Baseline aggregate findings](reports/baseline_qc.json)
- [Verification record](reports/phase1_verification.md)

**Current disposition: REVIEW.** The original scientific notebook has not yet been corrected or rerun. Do not treat the exploratory findings as validated clinical conclusions.

## Scientific QC - Phase 2 (under review)

The new [scientific QC module](src/scientific_qc.py) implements count-conserving taxonomy aggregation, complete-pair reconciliation, paired descriptive summaries and five preprocessing sensitivity scenarios. See the [methodology and run instructions](docs/SCIENTIFIC_QC.md), [independent aggregate reference](reports/phase2_independent_reference.json) and [change record](reports/phase2_change_record.md). For regression verification run `python -m src.verify_baseline`. [Verified CI run](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47114826271): 16 synthetic tests and the real-input aggregate regression passed on Python 3.12.3. The dataset remains under REVIEW. Run locally with explicit review acknowledgement. The historical notebook is unchanged; this is a separate exploratory correction layer.

## Reproducibility - Phase 3 (under review)

The [new exploratory pipeline](src/pipeline.py) runs input validation, paired scientific QC, five PCA scenarios, corrected group composition and paired-difference plots, and produces a versioned run manifest. It uses Python 3.12.3 and NumPy 2.2.6, with a separate pinned dependency file. See [run instructions and limitations](docs/REPRODUCIBILITY.md). CI verified 24/24 unit tests, real-input regression, nine valid SVGs per run, and 17 identical deterministic files from two full executions. See the [Phase 3 verification record](reports/phase3_verification.md) and [CI evidence](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47116463957). Outputs are local only while provenance and data-use terms remain unresolved.

## Quality documentation - Phase 4 (draft for owner review)

The [academic QA case study](docs/quality/README.md) connects actual historical code gaps to corrective and preventive controls, FMEA-style risk estimates, requirements traceability, verification and change records. The [final quality assessment](reports/FINAL_QUALITY_ASSESSMENT.md) distinguishes verified technical results from open scientific release gates. This is retrospective, AI-assisted academic documentation, not a regulated QMS or a signed audit. [Phase 4 verification record](reports/phase4_verification.md): 24/24 tests, dossier consistency (8 CAPA, 8 risks, 12 requirements, 4 open gates), actual-input regression and repeat-run verification passed in [CI](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47117551337). Data disposition remains REVIEW.

## Dataset Overview

- **tumorOTU.tsv** - OTU count matrix
- **tumorTax.csv** - taxonomic annotation (Order & Family)
- **tumorMetadata.tsv** - tissue-group labels and pairing key (ControlVar)

## Methods

- Data cleaning and merging OTU with taxonomy and metadata
- Aggregation by Family and Order
- Normalization and transformation
- Compositional analysis with CLR and Aitchison distance
- Principal Component Analysis and visualization

## Structure

- `tumorOTU.tsv`, `tumorTax.csv`, `tumorMetadata.tsv` - historical input tables at repository root (OTU file is CSV despite its extension)
- `microbiome_crc_analysis.ipynb` - historical Jupyter analysis
- `src/`, `tests/`, `docs/`, `reports/` - QA and analysis code, tests, documentation and aggregate reports
- `data_manifest.sha256` - baseline input fingerprints
- `requirements.txt` - historical notebook dependencies; `requirements-analysis.txt` - pinned new workflow dependency
- `LICENSE` - historical MIT code-licence designation

## Tools Used

- Historical environment: Python 3.10 listed in original README; notebook records Python 3.13.3. The new pipeline uses Python 3.12.3 and NumPy 2.2.6. The historical notebook is not rerun.
- pandas, numpy, seaborn, matplotlib
- scikit-learn for PCA

## Author

**Ruslan Kurmashev**  
MSc Computational Biology, Ireland  
[LinkedIn](https://linkedin.com/in/ruslankurmashev)  
[GitHub](https://github.com/Ruslan-Kurmashev)

## License and data use

The existing LICENSE records an MIT designation for project code. This does not establish a licence for upstream data. Confirm the full code licence and data-use/redistribution terms before a new release. See [data provenance](docs/DATA_PROVENANCE.md).
