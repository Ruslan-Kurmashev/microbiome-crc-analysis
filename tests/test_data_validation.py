import hashlib
import tempfile
import unittest
from pathlib import Path
from src.data_validation import FILES, ValidationError, audit


class InputIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write_inputs()
        self.manifest()

    def write_inputs(self):
        (self.root / FILES[0]).write_text(
            "OTU,A,B,C\nO1,2,3,1\nO2,0,1,1\n", encoding="utf-8")
        (self.root / FILES[1]).write_text(
            "OTU,Kingdom,Phylum,Class,Order,Family,Genus,Species\n"
            "O1,k,p,c,o__,f__,g,s\nO2,k,p,c,o,,g,s\n", encoding="utf-8")
        (self.root / FILES[2]).write_text(
            "#SampleID\tVar\tControlVar\nA\tHealthy\tP1\nB\tTumor\tP1\n",
            encoding="utf-8")

    def manifest(self):
        (self.root / "data_manifest.sha256").write_text(
            "".join(hashlib.sha256((self.root / f).read_bytes()).hexdigest()
                    + "  " + f + "\n" for f in FILES), encoding="utf-8")

    def replace(self, file, old, new):
        path = self.root / file
        path.write_text(path.read_text(encoding="utf-8").replace(old, new),
                        encoding="utf-8")
        self.manifest()

    def test_reconciliation_and_count_risk(self):
        report, rows = audit(self.root)
        self.assertEqual(report["status"], "REVIEW")
        self.assertEqual(report["samples"]["matched"], 2)
        self.assertEqual(report["samples"]["otu_only"], 1)
        self.assertEqual(report["samples"]["complete_pairs"], 1)
        self.assertEqual(report["counts"]["matched_total"], 6)
        self.assertEqual(report["taxonomy"]["Family"]["matched_counts_at_risk_of_drop"], 1)
        self.assertIn(("C", "otu_only"), rows)

    def test_checksum_mismatch(self):
        with (self.root / FILES[0]).open("a") as f:
            f.write("\n")
        with self.assertRaisesRegex(ValidationError, "checksum"):
            audit(self.root)

    def test_duplicate_sample(self):
        self.replace(FILES[0], "OTU,A,B,C", "OTU,A,A,C")
        with self.assertRaisesRegex(ValidationError, "duplicate"):
            audit(self.root)

    def test_duplicate_metadata(self):
        self.replace(FILES[2], "B\tTumor", "A\tTumor")
        with self.assertRaisesRegex(ValidationError, "duplicate"):
            audit(self.root)

    def test_invalid_count(self):
        self.replace(FILES[0], "O1,2,3,1", "O1,-2,3,1")
        with self.assertRaisesRegex(ValidationError, "non-negative integers"):
            audit(self.root)

    def test_taxonomy_mismatch(self):
        self.replace(FILES[1], "O2,k", "O3,k")
        with self.assertRaisesRegex(ValidationError, "reconcile"):
            audit(self.root)

    def test_invalid_pair(self):
        self.replace(FILES[2], "B\tTumor", "B\tHealthy")
        with self.assertRaisesRegex(ValidationError, "Pairing key"):
            audit(self.root)

    def test_zero_sample(self):
        self.replace(FILES[0], "O1,2,3,1", "O1,0,3,1")
        with self.assertRaisesRegex(ValidationError, "zero total"):
            audit(self.root)

    def test_incomplete_pair_after_matching(self):
        self.replace(FILES[2], "B\tTumor", "D\tTumor")
        report, _ = audit(self.root)
        self.assertEqual(report["samples"]["incomplete_pairs"], 1)
        self.assertEqual(report["samples"]["metadata_only"], 1)


if __name__ == "__main__":
    unittest.main()
