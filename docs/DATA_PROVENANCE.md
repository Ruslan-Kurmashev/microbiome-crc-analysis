# Data provenance and use boundaries

## Source identification

Baseline Git commit: `18f8f69a494d700185aa2cfe1ca6a53903d62e73`. The three source files in that commit are preserved unchanged. The SHA-256 manifest fingerprints these repository inputs, not original sequencing data.

| Input | Evidence | Lineage |
| --- | --- | --- |
| tumorMetadata.tsv | Compared against MLRepo `datasets/kostic/task.txt` (source blob `989843ef051533ab6a10f0d840e5bbf9ce653f10`): same complete text after removing trailing newline. | Verified match to metadata derivative |
| tumorOTU.tsv | Historical filename is .tsv but contents are CSV; 980 OTUs and 190 sample columns. Exact upstream OTU table, filtering and identifier mapping unknown. | Historical derivative |
| tumorTax.csv | 980 OTU annotations; exact upstream taxonomy release and processing unknown. | Historical derivative |

The verified metadata derivative describes paired colon biopsy samples from the Kostic 2012 study, including adjacent nonaffected and tumour tissue, not separate cohorts of healthy people and cancer patients. The 172 metadata rows constitute 86 complete pairs according to ControlVar. Eighteen additional OTU sample columns lack a matching task metadata row; the source task does not provide an exclusion rationale in the available records.

Sources:
- Kostic et al., Genome Research 2012, https://doi.org/10.1101/gr.126573.111
- MLRepo task description: https://knightslab.org/MLRepo/docs/kostic_healthy_tumor.html
- MLRepo task metadata: https://github.com/knights-lab/MLRepo/blob/master/datasets/kostic/task.txt

## Additional upstream reconciliation (3 December 2026)

- Compared all local OTU sample-column IDs against MLRepo `datasets/kostic/mapping-orig.txt` (blob `c93c9ea9745ba25e3988f71235a87b62de61a64d`): 190 of 190 IDs matched, with 190 mapping records.
- Compared local OTU count vectors against MLRepo Greengenes and RefSeq OTU tables after alignment by all 190 sample IDs. One-to-one multiset matching of complete numeric vectors yielded 311 of 980 local profiles matching Greengenes (3,228 upstream profiles; blob `675d772a48be0ff60892dca9919e077a60a1fb29`) and 280 of 980 matching RefSeq (908 upstream profiles; blob `6419613446b28e338731c76794e1504b93acb2da`).
- These comparisons establish a strong cohort link but do not establish which exact upstream feature table, taxonomy or processing history produced the local files. The counts above must not be interpreted as confirmed mapping of OTU identifiers or as a complete upstream reconstruction.

Upstream references:
- https://github.com/knights-lab/MLRepo/blob/master/datasets/kostic/mapping-orig.txt
- https://github.com/knights-lab/MLRepo/blob/master/datasets/kostic/gg/otutable.txt
- https://github.com/knights-lab/MLRepo/blob/master/datasets/kostic/refseq/otutable.txt

## Data use

Source attribution does not establish redistribution permission. The existing repository's MIT designation must not be interpreted as a licence for upstream data. The portfolio describes software verification against historical inputs and does not confer redistribution rights or assert a reconstruction from primary sequence data. No new sample-level derivatives are distributed. Existing inputs are preserved unchanged for historical traceability. The project is not a new scientific data release.
