import json
import unittest
from pathlib import Path

class Volume3Pages393To394(unittest.TestCase):
    def test_exact_negation_and_two_sides_of_need(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не любит ни одного надменного хвастуна', rows['v3-p393-02-ru'])
        self.assertIn('молитва в её время, затем доброе отношение к родителям', rows['v3-p393-03-ru'])
        self.assertIn('то же, что искренность', rows['v3-p394-02-ru'])
        self.assertIn('сердце любит одного Его', rows['v3-p394-06-ru'])
        self.assertIn('не находит Ему замены ни в ком другом', rows['v3-p394-06-ru'])
