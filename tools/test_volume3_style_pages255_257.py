import json
from pathlib import Path
import unittest

class Volume3Style255To257Test(unittest.TestCase):
    def test_attribution_and_direction_of_protection(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('передают как слова Пророка',rows['255-04'])
        self.assertIn('даёт им умереть в благополучии',rows['255-04'])
        self.assertIn('мой динн',rows['255-05'])
        self.assertIn('своих коней и невольников',rows['256-02'])
        self.assertIn('помимо воли самого раба',rows['257-01'])
        self.assertIn('Мусой',rows['257-05'])
        self.assertNotIn('Нуха',rows['257-05'])
