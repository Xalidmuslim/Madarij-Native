import json
import unittest
from pathlib import Path
class WitnessLightDistinctionTest(unittest.TestCase):
    def test_witness_and_lights_are_not_conflated(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('свидетельство об Истинном', rows['v3-p453-04-ru'])
        self.assertIn('Господь явил Себя не ему', rows['v3-p453-06-ru'])
        self.assertIn('не свет Пречистой Сущности', rows['v3-p453-06-ru'])
        self.assertIn('путь может оборваться', rows['v3-p454-03-ru'])
