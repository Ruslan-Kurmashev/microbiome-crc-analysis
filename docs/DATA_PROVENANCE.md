# Data provenance and use restrictions

## Status: PARTIALLY VERIFIED / OPEN

Baseline Git commit: `18f8f69a494d700185aa2cfe1ca6a53903d62e73`. The three source files in that commit are preserved unchanged. The SHA-256 manifest fingerprints these repository inputs, not original sequencing data.

| Input | Evidence | Status |
| --- | --- | --- |
| tumorMetadata.tsv | Compared against MLRepo `datasets/kostic/task.txt` (source blob `989843ef051533ab6a10f0d840e5bbf9ce653f10`): same complete text after removing trailing newline. | Verified match to metadata derivative |
| tumorOTU.tsv | Historical filename is .tsv but contents are CSV; 980 OTUs and 190 sample columns. Exact upstream OTU table, filtering and identifier mapping unknown. | Open |
| tumorTax.csv | 980 OTU annotations; exact upstream taxonomy release and processing unknown. | Open |

The verified metadata derivative describes paired colon biopsy samples from the Kostic 2012 study, including adjacent nonaffected and tumour tissue, not separate cohorts of healthy people and cancer patients. The 172 metadata rows constitute 86 complete pairs according to ControlVar. Eighteen additional OTU sample columns lack a matching task metadata row; why they were excluded is not yet established.

Sources:
- Kostic et al., Genome Research 2012, https://doi.org/10.1101/gr.126573.111
- MLRepo task description: https://knightslab.org/MLRepo/docs/kostic_healthy_tumor.html
- MLRepo task metadata: https://github.com/knights-lab/MLRepo/blob/master/datasets/kostic/task.txt

## Data use

Source attribution does not establish redistribution permission. The existing repository's MIT designation must not be interpreted as a licence for upstream data. Confirm the original dataset accession, exact files/transformations, and applicable data-use/redistribution terms before a new public data release or formal scientific claims. Do not publish new sample-level derivatives while this remains open. This branch adds code and aggregate findings only, and does not change the existing input files.
