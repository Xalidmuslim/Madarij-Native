import json
import unittest
from pathlib import Path
class RestlessnessDegreesTest(unittest.TestCase):
    def test_poem_and_explanation_are_distinct(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('повторять слова поэта', rows['v3-p445-01-ru'])
        self.assertIn('«борется», а не «побеждает»', rows['v3-p445-07-ru'])
        self.assertIn('словам о качествах', rows['v3-p446-02-ru'])
        self.assertIn('человеку не хватает терпения', rows['v3-p446-03-ru'])
