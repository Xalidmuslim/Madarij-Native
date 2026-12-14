import json
import unittest
from pathlib import Path
class RestlessnessAttributionTest(unittest.TestCase):
    def test_discusses_two_readings_and_role_of_patience(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('отнял утешение забвения', rows['v3-p443-02-ru'])
        self.assertIn('По-видимому, автор «Маназил» понял это так', rows['v3-p443-09-ru'])
        self.assertTrue(rows['v3-p444-02-ru'].startswith('Явный же смысл аята'))
        self.assertIn('Если же терпение остаётся, это всё ещё томление', rows['v3-p444-03-ru'])
