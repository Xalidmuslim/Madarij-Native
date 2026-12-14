import json
from pathlib import Path
import unittest

class Volume3Style186To188Test(unittest.TestCase):
    def test_sense_comparisons_and_quran_spans(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чем с остальными чувствами', rows['v3-p186-07-ru'])
        self.assertIn('которых не дали вам', rows['v3-p187-02-ru'])
        self.assertIn('أَبْصَارُهُمْ', rows['v3-p187-02-ru'])
        self.assertIn('{صُمٌّ بُكْمٌ عُمْيٌ}', rows['v3-p187-02-ru'])
        self.assertIn('слух выше зрения', rows['v3-p188-02-ru'])
        self.assertIn('Другие отдавали предпочтение зрению', rows['v3-p188-03-ru'])
        self.assertIn('Слух охватывает больше, а зрение воспринимает полнее', rows['v3-p188-04-ru'])
        self.assertIn('مَا كُنَّا فِي أَصْحَابِ السَّعِيرِ}', rows['v3-p188-05-ru'])
