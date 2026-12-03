# Microbiome CRC Analysis

**Reproducible computational biology | Data integrity | Quality engineering**

A complete academic software case study in the analysis of paired colorectal tumour and adjacent nonaffected tissue microbiome data. The project combines compositional analysis, data quality controls, reproducible Python workflows and evidence-linked QA documentation.

[![Academic QC verification](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/workflows/quality-check.yml/badge.svg?branch=qa%2Fdata-integrity)](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/workflows/quality-check.yml)
![Python 3.12.3](https://img.shields.io/badge/Python-3.12.3-3776AB)
![NumPy 2.2.6](https://img.shields.io/badge/NumPy-2.2.6-4D77CF)

## Project outcomes

| Metric | Verified outcome |
| --- | ---: |
| Input sample identifiers reconciled | 190 |
| Tissue samples analysed | 172 |
| Complete paired observations | 86 |
| Unmatched samples explicitly reported | 18 |
| OTU features in the input matrix | 980 |
| Matched counts conserved at Family and Order ranks | 794,081 |
| Unexplained count loss after correction | 0 |
| Preprocessing sensitivity scenarios | 5 |
| Scientific figures generated per run | 9 |
| Deterministic outputs reproduced exactly | 17 |
| Automated tests passed | 26/26 |
| QA records | 8 CAPA, 8 FMEA risks, 12 traceable requirements |

Technical outcomes are supported by actual-input regression, synthetic unit tests and repeated execution in a pinned environment. See the [portfolio verification report](reports/PORTFOLIO_VERIFICATION.md), [CI evidence](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47218909818) and [technical assessment](reports/FINAL_QUALITY_ASSESSMENT.md).

## What the project demonstrates

| Computational biology | Quality engineering |
| --- | --- |
| Paired tissue cohort reconciliation | Input fingerprinting and schema validation |
| Taxonomic aggregation and relative abundance | Count conservation and exception reporting |
| Centred log-ratio transformation and Aitchison distance | Sensitivity and regression verification |
| Principal component analysis using SVD | Reproducible execution and output manifests |
| Descriptive within-pair differences | ALCOA+, RCA, CAPA, FMEA and traceability |

## Workflow

```mermaid
flowchart TD
    A[OTU counts, taxonomy and metadata] --> B[Input validation and SHA-256]
    B --> C[Sample reconciliation and paired cohort]
    C --> D[Count-conserving taxonomic aggregation]
    C --> E[CLR and sensitivity analysis]
    E --> F[Paired PCA]
    D --> G[Composition and paired differences]
    F --> H[Reports and output manifest]
    G --> H
    H --> I[Regression and repeat-run verification]
```

## Verified quality improvement

The historical notebook is preserved as the baseline. Its inner joins excluded 18 unmatched samples without a separate report, and null taxonomy group keys omitted counts during aggregation. The current workflow makes these operations explicit and verifies conservation for every matched sample.

| Control | Historical implementation | Current implementation |
| --- | --- | --- |
| Sample reconciliation | Implicit inner join | Explicit matched and unmatched counts |
| Family-level count conservation | 50,205 counts omitted | 794,081 retained; loss 0 |
| Order-level count conservation | 2,226 counts omitted | 794,081 retained; loss 0 |
| Paired study structure | Pairing key omitted | 86 complete pairs retained |
| Preprocessing | Single zero replacement | Five declared scenarios |
| Repeatability | No automated evidence | Two executions; 17 matching hashes |

## Quick start

Use **Python 3.12.3**. From the repository root in a Bash-compatible shell:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --no-deps -r requirements-analysis.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m src.pipeline --exploratory --output-dir qc_output/run_001
```

The command returns exit 0 on successful technical execution. Results, figures and SHA-256 manifests are written to a new local directory. Run names must be unique. For Windows instructions, repeat-run checks and the full test suite, see [Reproducibility](docs/REPRODUCIBILITY.md).

```bash
python -m unittest discover -s tests -v
python -m src.verify_baseline
python -m src.verify_quality_dossier
```

## Documentation and evidence

| Resource | Description |
| --- | --- |
| [Scientific methodology](docs/SCIENTIFIC_QC.md) | Paired analysis, aggregation and preprocessing |
| [Reproducibility guide](docs/REPRODUCIBILITY.md) | Environment, commands and outputs |
| [Quality dossier](docs/quality/README.md) | ALCOA+, root cause analysis, CAPA, FMEA and change control |
| [Portfolio verification](reports/PORTFOLIO_VERIFICATION.md) | Final technical execution and test evidence |
| [Final technical assessment](reports/FINAL_QUALITY_ASSESSMENT.md) | Before/after findings and evidence |
| [Data provenance](docs/DATA_PROVENANCE.md) | Source matching and historical input lineage |
| [Scope and limitations](docs/SCOPE.md) | Scientific boundaries, data-use scope and authorship |

## Repository structure

```text
src/                   Analysis, QC and verification modules
tests/                 Automated tests
docs/                  Methodology and quality documentation
reports/               Aggregate findings and verification evidence
.github/workflows/     Continuous integration
requirements-analysis.txt
.python-version
data_manifest.sha256
microbiome_crc_analysis.ipynb  Historical analysis
tumorOTU.tsv                   Historical count table (CSV format)
tumorTax.csv                   Taxonomy
tumorMetadata.tsv              Paired tissue metadata
```

## Reference and scope

Kostic et al. (2012), *Genomic analysis identifies association of Fusobacterium with colorectal carcinoma*, Genome Research. [DOI](https://doi.org/10.1101/gr.126573.111). Metadata match the [MLRepo Kostic task](https://github.com/knights-lab/MLRepo/tree/master/datasets/kostic). The exact feature-table and taxonomy lineage is incomplete; the 18 excluded samples lack a documented upstream rationale in the available records.

This is a technically verified descriptive software and QA case study, not a clinical validation study or a regulated quality system. The existing MIT code-licence designation does not establish rights to upstream data. New sample-level outputs remain local. See [scope and limitations](docs/SCOPE.md).

## Author

**Ruslan Kurmashev**  
Computational Biology | Biomedical Research | Data Quality  
[LinkedIn](https://www.linkedin.com/in/ruslankurmashev/) · [GitHub](https://github.com/Ruslan-Kurmashev)

Historical analysis by the repository owner; subsequent improvements developed with AI assistance and verified through automated and independent computational checks.
