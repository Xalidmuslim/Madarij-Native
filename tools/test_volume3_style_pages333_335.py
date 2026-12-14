import json
from pathlib import Path
import unittest


class Volume3Style333To335Test(unittest.TestCase):
    def test_speakers_and_two_explanations_of_the_ark(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('читал стихи Абдуллаха ибн Равахи', rows['333-03'])
        self.assertIn('говорится в прежних книгах', rows['333-05'])
        self.assertTrue(rows['334-07'].startswith('[Говорили также'))
        self.assertIn('обретали умиротворение оттого, что он к ним приходил', rows['335-03'])
        self.assertIn('в самом ковчеге', rows['335-04'])
        self.assertIn('для их пророков', rows['335-05'])
