import json
from pathlib import Path
import unittest

class Volume3Style258To260Test(unittest.TestCase):
    def test_speakers_actors_and_poem(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Господь возвысил Пророка над Мусой. Муса повысил',rows['259-01'])
        self.assertIn('от «джабайту аш-шай’»',rows['259-04'])
        self.assertIn('поговорив с Аллахом',rows['260-04'])
        self.assertIn('Муса исполнит возложенное на него, Аллах заберёт этот след',rows['260-07'])
