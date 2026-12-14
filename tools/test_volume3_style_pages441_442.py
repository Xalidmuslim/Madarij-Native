import json
import unittest
from pathlib import Path
class LoveAndLongingTest(unittest.TestCase):
    def test_repeated_quote_and_relationships(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('посеянное любовью, которая растёт по краям дарованных милостей', rows['v3-p441-04-ru'])
        self.assertIn('«Его тянут к себе радости»', rows['v3-p442-07-ru'])
        self.assertIn('человек, испытывающий такое томление', rows['v3-p442-08-ru'])
