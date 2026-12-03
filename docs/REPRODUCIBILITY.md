# Reproducible computational workflow

## Scope and scientific choices

The new pipeline is a reproducible replacement for the exploratory steps in the historical notebook, not a claim that the notebook itself has been rerun. The scope is descriptive computational analysis, not clinical validation or regulated-system qualification. See [scope and limitations](SCOPE.md).

The program reuses the Phase 1/2 integrity checks, paired cohort reconciliation and count-conserving aggregation. PCA uses full SVD on column-centred CLR values, without further feature scaling, for all five previously declared preprocessing scenarios. Sign orientation is fixed by the largest absolute loading; near-tied axes are rejected rather than silently interpreted. PCA scores are plotted with a common physical scale on both axes and connections between paired samples. Taxon composition plots compare group mean relative abundance, using eight annotated categories selected by pooled abundance, plus unknown and other. Paired difference plots use these same categories (except other), with descriptive means only. All plots use neutral tissue labels instead of implying independent healthy controls.

## Environment

Python 3.12.3 and NumPy 2.2.6 are pinned; NumPy is the only external dependency of this workflow. The legacy requirements.txt remains unchanged for the historical notebook. The new requirements-analysis.txt is separate. BLAS thread settings must be set to one before process start. This is a version-pinned environment, not a fully locked operating-system image or wheel-hash supply-chain lock. Exact repeated-run output is tested in the same CI environment; cross-platform bitwise equality is not asserted.

Example (bash; from repository root):

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install --no-deps -r requirements-analysis.txt
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python -m unittest discover -s tests -v
    python -m src.verify_baseline
    python -m src.pipeline --exploratory --output-dir qc_output/run_a
    python -m src.pipeline --exploratory --output-dir qc_output/run_b
    python -m src.verify_reproducibility qc_output/run_a qc_output/run_b

Use exactly Python 3.12.3. On PowerShell set each environment variable with $env:VARIABLE = "1" and activate .venv/Scripts/Activate.ps1. The exploratory CLI returns exit 0 for successful execution and exit 1 for an execution failure; argument errors use exit 2. Data disposition is recorded separately in the reports. The legacy --allow-review option retains its original exit-2 success convention.

## Run evidence

Each run uses a new directory within qc_output (gitignored). It contains input/scientific QC JSON, sample reconciliation CSV, paired descriptive summaries, five PCA SVGs and corresponding coordinates, two composition SVGs, two paired difference SVGs, analysis summary and a SHA-256 output manifest. The manifest records input and source hashes, UTC run time, environment and thread settings. A failed run is marked incomplete. Repeated-run verification checks every file against its manifest, requires the complete declared output inventory, validates all SVG documents and paired CSV row counts, and compares deterministic outputs exactly; time-bearing QC reports and run manifests intentionally differ.

Keep individual coordinates, sample identifiers and new data derivatives local. See [data provenance](DATA_PROVENANCE.md). CI generates figures and CSVs in ephemeral runner storage, verifies them and removes them; only aggregate verification is logged. The local figures are descriptive outputs; the automated checks establish structure, not scientific interpretation.

The CI workflow checks synthetic fixtures, actual-input regression, two full runs and repeated-output SHA-256 equality. See GitHub Actions for the actual status; a successful CI result verifies the software and does not establish clinical validity or data-use permission.

## Observed verification

[Phase 3 verification record](../reports/phase3_verification.md) documents the successful strengthened CI run, its aggregate outcomes and remaining limitations.
