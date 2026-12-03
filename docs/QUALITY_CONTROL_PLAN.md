# Input data integrity control plan

Scope: exploratory academic workflow, informed by ALCOA+ concepts; not a validated GxP system.

| Control | Acceptance / action |
| --- | --- |
| File integrity | SHA-256 equals recorded baseline for all three files. Any mismatch: FAIL; investigate, do not regenerate manifest automatically. |
| Schema | Strict delimiter, header, row width, unique nonblank identifiers. Any violation: FAIL. |
| Counts | Nonnegative integer counts, no blank values, positive totals per sample. Any violation: FAIL. |
| Taxonomy | One row per OTU; matching ID sets mandatory. Missing rank annotation: REVIEW and define treatment before aggregation. |
| Sample reconciliation | Explicit matched, OTU-only and metadata-only counts. Any mismatch: REVIEW; exclusion must be justified. |
| Pairing | One Healthy and one Tumor per ControlVar in metadata. Malformed pairs: FAIL. Incomplete pairs after matching: REVIEW. |
| Provenance | Historical file lineage and data-use scope are documented in [DATA_PROVENANCE.md](DATA_PROVENANCE.md); the machine-readable data status is separate from execution status. |

Run the historical Phase 1 validator from the repository root using Python 3.10+ (standard library only). For all current tests, including the NumPy-based Phase 3 tests, use the [pinned environment](REPRODUCIBILITY.md):

```bash
python -m unittest discover -s tests -v
python src/data_validation.py --output-dir qc_output/run_001
```

Exit codes: 0 = PASS; 1 = FAIL; 2 = REVIEW. REVIEW is expected for the current historical inputs and is not an approval to proceed with a regulated analysis. The fixed-baseline validator retains the historical data disposition. Use the unified exploratory pipeline for conventional successful process exit codes. A new output directory is required for every run. Do not commit the sample-level reconciliation file. Store it privately. No raw input is modified by this script.

The manifest was generated from the exact baseline text supplied by the GitHub file API. Runtime verification uses raw file bytes; check line-ending settings if a checkout differs. Never simply regenerate a checksum to resolve a mismatch.

Baseline aggregate findings are an independent inspection, not output of the Python validator or evidence of successful execution. The exact committed Python source and tests were executed locally on synthetic fixtures; see [verification record](../reports/phase1_verification.md). The committed Python validator has now passed real-input regression in [GitHub Actions](https://github.com/Ruslan-Kurmashev/microbiome-crc-analysis/actions/runs/47114826271); see [scope and limitations](SCOPE.md) for interpretation. Phase 2 subsequently implemented aggregation, paired design and zero replacement controls; Phase 1 intentionally did not modify the scientific notebook.

Reference: MHRA, Guidance on GxP data integrity (contextual learning reference only), https://www.gov.uk/government/publications/guidance-on-gxp-data-integrity .
