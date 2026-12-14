import json
from pathlib import Path
import unittest

class Volume3Style213To215Test(unittest.TestCase):
    def test_remembrance_attributions_simile_and_hadith(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('В одном божественном предании',rows['v3-p213-02-ru'])
        self.assertIn('Были словно канаты колодца',rows['v3-p213-03-ru'])
        self.assertNotIn('пронзали',rows['v3-p213-03-ru'])
        self.assertIn('те, кто держится поодиночке',rows['v3-p214-08-ru'])
        self.assertIn('люди сидят и поминают Аллаха',rows['v3-p215-02-ru'])
        self.assertIn('не потому, что заподозрил вас',rows['v3-p215-03-ru'])
        self.assertIn('ещё влажен от поминания Аллаха',rows['v3-p215-04-ru'])
