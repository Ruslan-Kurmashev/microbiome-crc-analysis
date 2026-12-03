import json
import hashlib
import tempfile
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from src.data_validation import ValidationError
from src.pipeline import pca, main
from src.visualisation import pca_svg, composition_svg, paired_difference_svg
from src.scientific_qc import paired_summary
from src.verify_reproducibility import compare_runs, validate_pipeline_outputs


class ReproducibilityTests(unittest.TestCase):
    def test_exploratory_cli_success_and_legacy_exit(self):
        result = {'complete_pairs': 1, 'counts_before_aggregation': 10, 'pca': {}}
        for option, expected in (('--exploratory', 0), ('--allow-review', 2)):
            with patch('sys.argv', ['pipeline', option, '--output-dir', 'qc_output/test']), \
                 patch('src.pipeline.run_pipeline', return_value=result), redirect_stdout(StringIO()) as out:
                self.assertEqual(main(), expected)
                self.assertEqual(json.loads(out.getvalue())['data_disposition'], 'REVIEW')

    def test_exploratory_cli_requires_explicit_scope(self):
        with patch('sys.argv', ['pipeline', '--output-dir', 'qc_output/test']), redirect_stderr(StringIO()):
            with self.assertRaises(SystemExit) as exc:
                main()
            self.assertEqual(exc.exception.code, 2)

    def test_pca_known_variance(self):
        scores, ratios, separated = pca([[3,0],[-3,0],[0,1],[0,-1]])
        np.testing.assert_allclose(ratios, [.9,.1])
        np.testing.assert_allclose(scores.mean(axis=0), [0,0], atol=1e-12)
        self.assertTrue(separated)

    def test_pca_orientation(self):
        a, ra, _ = pca([[3,0],[-3,0],[0,1],[0,-1]])
        b, rb, _ = pca([[3,0],[-3,0],[0,1],[0,-1]])
        np.testing.assert_array_equal(a,b)
        self.assertEqual(ra,rb)

    def test_pca_rejects_constant(self):
        with self.assertRaises(ValidationError):
            pca([[1,2],[1,2]])

    def test_pca_flags_tied_axes(self):
        _, _, separated = pca([[1,0],[-1,0],[0,1],[0,-1]])
        self.assertFalse(separated)

    def test_svg_valid_and_paired(self):
        svg = ET.fromstring(pca_svg([[1,2],[2,1],[-1,-1],[0,0]], [.7,.2], 'test'))
        ns = {'s':'http://www.w3.org/2000/svg'}
        self.assertEqual(len(svg.findall('s:circle',ns)),6)
        self.assertEqual(len([x for x in svg.findall('s:line',ns) if x.attrib.get('opacity')=='0.3']),2)

    def test_composition_and_difference_svg(self):
        names, matrix = ['Unknown','f__A&B'], [[1,3],[2,2],[3,1],[1,3]]
        for svg in (composition_svg(names,matrix,'Family'),
                    paired_difference_svg(names,matrix,paired_summary(names,matrix),'Family')):
            self.assertIn('A&amp;B',svg)
            ET.fromstring(svg)

    def test_incomplete_pipeline_inventory(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)
            (path/'run_manifest.json').write_text(json.dumps({'output_sha256': {}, 'deterministic_outputs': []}))
            with self.assertRaisesRegex(ValueError, 'Missing or unexpected'):
                validate_pipeline_outputs(path)

    def test_compare_run_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            paths = [Path(d)/p for p in ('a','b')]
            for p in paths:
                p.mkdir()
                (p/'x.svg').write_text('<svg/>')
                m = {'status':'REVIEW','python':'test','numpy':'test','platform':'test',
                     'input_sha256':{},'source_sha256':{},'thread_settings':{},
                     'deterministic_outputs':['x.svg'],
                     'output_sha256':{'x.svg':hashlib.sha256((p/'x.svg').read_bytes()).hexdigest()}}
                (p/'run_manifest.json').write_text(json.dumps(m))
            self.assertEqual(compare_runs(*paths),1)
            (paths[1]/'x.svg').write_text('changed')
            with self.assertRaisesRegex(ValueError,'checksum'):
                compare_runs(*paths)


if __name__ == '__main__':
    unittest.main()
