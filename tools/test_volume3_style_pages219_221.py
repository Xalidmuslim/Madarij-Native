import json
from pathlib import Path
import unittest

class Volume3Style219To221Test(unittest.TestCase):
    def test_hadith_agents_and_commentary_attribution(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Кто поминает Меня про себя, того Я поминаю в Себе',rows['v3-p219-01-ru'])
        self.assertIn('Его милости, блага, благодеяния и дары',rows['v3-p219-02-ru'])
        self.assertIn('когда в поминании сходятся сердце и язык',rows['v3-p219-03-ru'])
        self.assertIn('когда тебя помянул Истинный',rows['v3-p219-05-ru'])
        self.assertIn('Аллах не имел в виду этот смысл',rows['v3-p220-02-ru'])
        self.assertIn('ошибочно приписал',rows['v3-p220-04-ru'])
        self.assertIn('как указание, а не как толкование аята',rows['v3-p221-06-ru'])
