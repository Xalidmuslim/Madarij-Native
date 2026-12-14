import json
import unittest
from pathlib import Path

class Volume3Pages384To386(unittest.TestCase):
    def test_comparisons_and_quotation_remain_separate(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чем многобожники любят своих богов', rows['v3-p385-05-ru'])
        self.assertIn('чем многобожники любят Самого Аллаха', rows['v3-p386-02-ru'])
        self.assertIn('между Аллахом и теми, кого к Нему приравняли', rows['v3-p386-03-ru'])
        self.assertIn('Ибн Таймийя', rows['v3-p386-05-ru'])
        self.assertIn('{تالله إن كنا لفي ضلال مبين إذ نسويكم برب العالمين}', rows['v3-p386-07-ru'])
