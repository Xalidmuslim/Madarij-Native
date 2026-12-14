import json
import unittest
from pathlib import Path
class WajdDirectionAndMetaphorTest(unittest.TestCase):
    def test_internal_call_and_metaphor(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('от уха он возвращается к духу, из которого и исходил', rows['v3-p463-01-ru'])
        self.assertIn('ошибочно считает его обращением извне', rows['v3-p463-01-ru'])
        self.assertIn('душа, движимая своими своекорыстными желаниями', rows['v3-p464-03-ru'])
        self.assertIn('по договору выкупает свободу', rows['v3-p465-01-ru'])
