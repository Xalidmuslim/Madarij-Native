import json
import unittest
from pathlib import Path

class Volume3Pages378To380(unittest.TestCase):
    def test_modal_distinction_and_authorial_objection(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('есть по Его воле', rows['v3-p378-05-ru'])
        self.assertIn('камень', rows['v3-p378-05-ru'])
        self.assertNotIn('проглотил камень', rows['v3-p378-05-ru'])
        self.assertIn('Своим велениям в религии', rows['v3-p378-06-ru'])
        self.assertIn('слиянии', rows['v3-p379-01-ru'])
        self.assertIn('не убывает от холодности', rows['v3-p380-05-ru'])
        self.assertIn('Но здесь есть возражение', rows['v3-p380-07-ru'])
