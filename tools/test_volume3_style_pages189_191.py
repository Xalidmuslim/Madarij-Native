import json
from pathlib import Path
import unittest

class Volume3Style189To191Test(unittest.TestCase):
    def test_outward_sense_and_inner_perception(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('وَهُمْ لَا يُبْصِرُونَ}', rows['v3-p189-02-ru'])
        self.assertIn('нет зрения, чтобы тебя увидеть', rows['v3-p189-04-ru'])
        self.assertIn('Но слуха сердца у них не было', rows['v3-p189-06-ru'])
        self.assertIn('Если бы они слышали так', rows['v3-p189-06-ru'])
        self.assertIn('почти не случается', rows['v3-p190-03-ru'])
        final=rows['v3-p191-03-ru']
        self.assertIn('внимает слухом, присутствуя сердцем',final)
        self.assertNotIn('إِنَّ فِي ذَٰلِكَ',final)
        self.assertIn('малая доля',final)
