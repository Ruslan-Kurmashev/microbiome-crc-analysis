"""Read-only input QC for the CRC microbiome exploratory project.

No third-party packages required. A REVIEW result is not approval for analysis.
Exit codes: 0 = PASS, 1 = FAIL, 2 = REVIEW (unresolved issues).
"""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

FILES = ("tumorOTU.tsv", "tumorTax.csv", "tumorMetadata.tsv")
BASELINE = "18f8f69a494d700185aa2cfe1ca6a53903d62e73"


class ValidationError(ValueError):
    pass


def read_manifest(root):
    result = {}
    for line in (root / "data_manifest.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in result or not re.fullmatch(r"[a-f0-9]{64}", digest):
            raise ValidationError("Invalid or duplicate manifest entry")
        result[name] = digest
    if set(result) != set(FILES):
        raise ValidationError("Manifest must contain exactly the three input files")
    return result


def read_table(path, delimiter):
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle, delimiter=delimiter, strict=True))
    if len(rows) < 2 or not rows[0]:
        raise ValidationError(f"{path.name}: empty table")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValidationError(f"{path.name}: inconsistent row width")
    return rows[0], rows[1:]


def require_unique(values, name):
    if any(not x or x != x.strip() for x in values):
        raise ValidationError(f"{name}: blank or whitespace-padded identifier")
    if len(values) != len(set(values)):
        raise ValidationError(f"{name}: duplicate identifier")


def audit(root):
    root = Path(root)
    expected = read_manifest(root)
    actual = {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in FILES}
    if expected != actual:
        raise ValidationError("Input checksum mismatch; do not overwrite the baseline manifest")

    # Historical .tsv filename is misleading: the OTU table is comma-separated.
    oh, otu = read_table(root / FILES[0], ",")
    th, tax = read_table(root / FILES[1], ",")
    mh, meta = read_table(root / FILES[2], "\t")
    if oh[0] != "OTU" or len(oh) < 2:
        raise ValidationError("Unexpected OTU header")
    if th != ["OTU", "Kingdom", "Phylum", "Class", "Order", "Family", "Genus", "Species"]:
        raise ValidationError("Unexpected taxonomy schema")
    if mh != ["#SampleID", "Var", "ControlVar"]:
        raise ValidationError("Unexpected metadata schema")

    samples = oh[1:]
    features = [row[0] for row in otu]
    tax_ids = [row[0] for row in tax]
    meta_ids = [row[0] for row in meta]
    for values, name in ((samples, "Sample IDs"), (features, "OTU IDs"),
                         (tax_ids, "Taxonomy IDs"), (meta_ids, "Metadata IDs")):
        require_unique(values, name)
    if set(features) != set(tax_ids):
        raise ValidationError("Taxonomy and OTU feature identifiers do not reconcile")
    if any(row[1] not in {"Healthy", "Tumor"} for row in meta):
        raise ValidationError("Unexpected metadata group label")
    if any(not row[2] or row[2] != row[2].strip() for row in meta):
        raise ValidationError("Blank or whitespace-padded pairing identifier")

    pairs = defaultdict(list)
    for _, group, pair in meta:
        pairs[pair].append(group)
    if any(sorted(groups) != ["Healthy", "Tumor"] for groups in pairs.values()):
        raise ValidationError("Pairing key must identify one Healthy and one Tumor sample")

    sums = [0] * len(samples)
    zero_count = 0
    matched_zero_count = 0
    matched_total = 0
    matched_all_zero_features = 0
    missing_tax_counts = {"Family": 0, "Order": 0}
    missing_tax_features = {"Family": 0, "Order": 0}
    placeholder_tax_features = {"Family": 0, "Order": 0}
    taxonomy = {row[0]: row for row in tax}
    sample_set, meta_set = set(samples), set(meta_ids)
    matched_indexes = [i for i, sample in enumerate(samples) if sample in meta_set]
    if not matched_indexes:
        raise ValidationError("No matching samples")

    for row in otu:
        tokens = row[1:]
        if any(not re.fullmatch(r"[0-9]+", token) for token in tokens):
            raise ValidationError("Counts must be non-negative integers without blanks")
        values = [int(token) for token in tokens]
        for i, value in enumerate(values):
            sums[i] += value
        zero_count += values.count(0)
        matched = [values[i] for i in matched_indexes]
        subtotal = sum(matched)
        matched_total += subtotal
        matched_zero_count += matched.count(0)
        matched_all_zero_features += int(subtotal == 0)
        for level in missing_tax_counts:
            value = taxonomy[row[0]][th.index(level)].strip()
            if not value:
                missing_tax_features[level] += 1
                missing_tax_counts[level] += subtotal
            elif value == level[0].lower() + "__":
                placeholder_tax_features[level] += 1
    if any(total == 0 for total in sums):
        raise ValidationError("At least one sample has zero total counts")

    counts_only = sample_set - meta_set
    metadata_only = meta_set - sample_set
    matched_pairs = defaultdict(list)
    for sample, group, pair in meta:
        if sample in sample_set:
            matched_pairs[pair].append(group)
    complete_pairs = sum(sorted(groups) == ["Healthy", "Tumor"]
                         for groups in matched_pairs.values())
    incomplete_pairs = len(pairs) - complete_pairs
    warnings = []
    if counts_only or metadata_only:
        warnings.append("Unmatched samples require documented exclusion/reconciliation")
    if incomplete_pairs:
        warnings.append("Incomplete pairs after sample reconciliation")
    if any(missing_tax_features.values()) or any(placeholder_tax_features.values()):
        warnings.append("Incomplete taxonomy requires an explicit aggregation policy")
    if matched_all_zero_features:
        warnings.append("All-zero features after matching require preprocessing review")
    warnings.append("OTU/taxonomy provenance and redistribution terms remain unverified")
    n_matched = len(matched_indexes)
    report = {
        "status": "REVIEW" if warnings else "PASS",
        "scope": "Academic input integrity review; not GxP certification",
        "baseline_commit": BASELINE,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "sha256": actual,
        "samples": {
            "otu": len(samples), "metadata": len(meta_ids), "matched": n_matched,
            "otu_only": len(counts_only), "metadata_only": len(metadata_only),
            "matched_groups": dict(sorted(Counter(row[1] for row in meta if row[0] in sample_set).items())),
            "complete_pairs": complete_pairs, "incomplete_pairs": incomplete_pairs,
        },
        "counts": {
            "features": len(features), "cells": len(features) * len(samples),
            "zero_cells": zero_count, "total": sum(sums),
            "matched_cells": len(features) * n_matched, "matched_zero_cells": matched_zero_count,
            "matched_total": matched_total, "matched_all_zero_features": matched_all_zero_features,
        },
        "taxonomy": {
            level: {
                "blank_features": missing_tax_features[level],
                "placeholder_features": placeholder_tax_features[level],
                "matched_counts_at_risk_of_drop": missing_tax_counts[level],
            } for level in missing_tax_counts
        },
        "warnings": warnings,
    }
    reconciliation = [(sample, "matched" if sample in meta_set else "otu_only")
                      for sample in samples]
    reconciliation.extend((sample, "metadata_only") for sample in sorted(metadata_only))
    return report, reconciliation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output-dir", type=Path, help="New directory for local QC reports; must not exist")
    args = parser.parse_args()
    try:
        report, reconciliation = audit(args.root)
        if args.output_dir:
            args.output_dir.mkdir(parents=True, exist_ok=False)
            (args.output_dir / "qc_summary.json").write_text(
                json.dumps(report, indent=2) + "\n", encoding="utf-8")
            # Sample identifiers stay local; do not commit without data-use permission.
            with (args.output_dir / "sample_reconciliation.csv").open("w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["SampleID", "status"])
                writer.writerows(reconciliation)
        print(json.dumps(report, indent=2))
        return 2 if report["status"] == "REVIEW" else 0
    except (OSError, ValueError, csv.Error) as exc:
        print(json.dumps({"status": "FAIL", "reason": str(exc)}, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
