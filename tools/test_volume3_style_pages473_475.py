import json
import unittest
from pathlib import Path
class HayamanDegreesTest(unittest.TestCase):
    def test_passing_state_and_contemplation_are_distinct(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('длится дольше, чем внезапное изумление', rows['v3-p473-01-ru'])
        self.assertIn('передаваемых словах', rows['v3-p473-05-ru'])
        self.assertIn('не ищут ради него самого', rows['v3-p474-02-ru'])
        self.assertIn('в созерцании перестаёт восприниматься', rows['v3-p475-04-ru'])
        self.assertIn('не является посланником', rows['v3-p475-07-ru'])
