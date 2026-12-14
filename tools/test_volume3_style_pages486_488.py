import json
import unittest
from pathlib import Path
class TasteAndFindingDistinctionTest(unittest.TestCase):
    def test_difference_between_terms(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('сладость, которую обретают', rows['v3-p486-02-ru']['ru'])
        self.assertNotIn('عدن', rows['v3-p487-02-ru']['ar'])
        self.assertIn('обретение сладости выше', rows['v3-p488-02-ru']['ru'])
        self.assertIn('(وَجْدٌ)',rows['v3-p488-03-ru']['ru'])
        self.assertIn('(وُجُودٌ)',rows['v3-p488-03-ru']['ru'])
        self.assertIn("وَجَدَ بِالشَّيْءِ",rows["v3-p488-03-ru"]["ru"])
