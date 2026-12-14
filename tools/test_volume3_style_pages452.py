import json
import unittest
from pathlib import Path
class VeilsDistinctionTest(unittest.TestCase):
    def test_two_veils_and_scope_of_reported_opinion(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('до чего достигает Его взор', rows['v3-p452-01-ru'])
        self.assertIn('никто из людей не может рассчитывать', rows['v3-p452-03-ru'])
        self.assertIn('Первая же, завеса души', rows['v3-p452-03-ru'])
        self.assertIn('автор «Маназил» подразумевает', rows['v3-p452-05-ru'])
        self.assertIn('явное заблуждение', rows['v3-p453-02-ru'])
