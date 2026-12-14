import json
import unittest
from pathlib import Path
class WujudAndCallersTest(unittest.TestCase):
    def test_wujud_and_two_callers(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('это обращение лишь в его воображении', rows['v3-p461-06-ru'])
        a=rows['v3-p462-02-ru']
        self.assertTrue(a.startswith('Мы не отрицаем вуджуд'))
        self.assertIn('в начале пути — Книга Аллаха', a)
        self.assertIn('над путём — увещеватель Аллаха', a)
