import json
import unittest
from pathlib import Path


class FinalTranscriptionRecoveryTest(unittest.TestCase):
    def test_repairs_match_print_and_russian(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('{قَالَا رَبَّنَا', rows['v3-p148-03-ru']['ar'])
        self.assertIn('Они оба сказали', rows['v3-p148-03-ru']['ru'])
        self.assertIn('وجعلوا هذا الإلحاد غاية المعارف', rows['v3-p539-04-ru']['ar'])
        self.assertIn('это отступление от веры', rows['v3-p539-04-ru']['ru'])
