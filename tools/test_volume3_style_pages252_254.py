import json
from pathlib import Path
import unittest
class Volume3Style252To254Test(unittest.TestCase):
    def test_paired_terms_scope_and_transition(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('до Которого ничего не было',rows['v3-p252-03-ru'])
        self.assertIn('ищи Меня — найдёшь Меня',rows['v3-p252-07-ru'])
        self.assertIn('если Меня не найдёшь, упустишь всё',rows['v3-p252-07-ru'])
        self.assertIn('после того, как был избран',rows['v3-p254-03-ru'])
        self.assertIn('Стремящийся сам несёт ношу, а избранного несут',rows['v3-p254-04-ru'])
        self.assertIn("стремящийся идёт, а избранный летит",rows["v3-p254-06-ru"])
        self.assertIn('رَبِّكَ}',rows['v3-p254-08-ru'])
