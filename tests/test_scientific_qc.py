import math
import unittest
from src.data_validation import ValidationError
from src.scientific_qc import aggregate, clr, distances, paired_summary, sensitivity, scientific_audit
import test_data_validation


class ScientificQCTests(unittest.TestCase):
    def test_aggregate_preserves_sample_totals(self):
        matrix = [[2, 3, 5], [7, 11, 13]]
        features = ['a', 'b', 'c']
        tax = {'a': {'Family': ''}, 'b': {'Family': 'f__'}, 'c': {'Family': 'f__X'}}
        names, output, loss = aggregate(matrix, features, tax, 'Family')
        self.assertEqual(names, ['Unknown', 'f__X'])
        self.assertEqual(output, [[5, 5], [18, 13]])
        self.assertEqual(loss, 9)
        self.assertEqual(list(map(sum, matrix)), list(map(sum, output)))

    def test_paired_difference_direction(self):
        result = paired_summary(['X', 'Y'], [[1, 3], [3, 1], [1, 1], [1, 1]])
        self.assertAlmostEqual(result[0]['mean_difference'], .25)
        self.assertEqual(result[0]['positive_pairs'], 1)
        self.assertEqual(result[0]['zero_difference_pairs'], 1)
        self.assertAlmostEqual(result[1]['mean_difference'], -.25)

    def test_clr_centering_and_distance(self):
        matrix, n = clr([[1, 4], [4, 1]], .5)
        self.assertEqual(n, 2)
        self.assertAlmostEqual(sum(matrix[0]), 0)
        d, paired = distances(matrix)
        self.assertAlmostEqual(d[0], math.sqrt(2) * math.log(4))
        self.assertEqual(d, paired)

    def test_all_zero_feature_filter(self):
        _, n = clr([[1, 4, 0], [4, 1, 0]], .5, drop_all_zero=True)
        self.assertEqual(n, 2)

    def test_filter_must_not_erase_sample(self):
        with self.assertRaises(ValidationError):
            clr([[1, 0, 0], [0, 2, 3]], .5, min_prevalence=.75)

    def test_sensitivity_reports_constant_correlation(self):
        result = sensitivity([[1, 2], [1, 2]])
        self.assertIsNone(result[0]['distance_pearson_vs_legacy'])

    def test_end_to_end_synthetic(self):
        fixture = test_data_validation.InputIntegrityTests('test_reconciliation_and_count_risk')
        fixture.setUp()
        try:
            report, paired = scientific_audit(fixture.root)
            self.assertEqual(report['status'], 'REVIEW')
            self.assertEqual(report['complete_pairs_analysed'], 1)
            self.assertEqual(report['counts_before_aggregation'], 6)
            self.assertEqual(report['aggregation']['Family']['unexplained_loss'], 0)
            self.assertEqual(report['aggregation']['Family']['legacy_counts_at_risk'], 1)
            self.assertTrue(paired['Family'])
        finally:
            fixture.doCleanups()


if __name__ == '__main__':
    unittest.main()
