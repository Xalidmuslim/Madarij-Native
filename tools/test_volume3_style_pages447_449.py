import json
import unittest
from pathlib import Path
class ThirstReadingsTest(unittest.TestCase):
    def test_witness_and_thirst_readings_both_retained(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('к тому, на что надеются', rows['v3-p448-02-ru']['ru'])
        self.assertIn('يَرْوِيهِ', rows['v3-p448-08-ru']['ru'])
        self.assertIn('يُرْوِيهِ', rows['v3-p449-02-ru']['ru'])
        self.assertIn('чтения «передаст»', rows['v3-p449-03-ru']['ru'])
        self.assertNotIn('فلما أفل', rows['v3-p447-02-ru']['ar'])
