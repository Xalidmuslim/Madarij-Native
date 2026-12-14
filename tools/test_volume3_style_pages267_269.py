import json
from pathlib import Path
import unittest

class Volume3Style267To269Test(unittest.TestCase):
    def test_both_pilgrimages_and_limited_continuity(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Его источник — исполнение повеления',rows['267-08'])
        self.assertIn('своё переселение к Истинному непрерывным',rows['268-04'])
        self.assertIn('своё переселение к Истинному непрерывным',rows['268-08'])
        self.assertIn('пока не встретится с Аллахом',rows['269-01'])
        self.assertIn('два переселения',rows['269-03'])
        self.assertIn('установления для внешнего и внутреннего',rows['269-04'])
        self.assertIn('на Мосту из-за стены',rows['269-05'])
