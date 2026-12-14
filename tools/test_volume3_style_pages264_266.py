import json
from pathlib import Path
import unittest

class Volume3Style264To266Test(unittest.TestCase):
    def test_intention_and_attributed_discernment(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('человек всецело обращён к Аллаху сердцем',rows['264-01'])
        self.assertIn('Они влияют друг на друга',rows['264-06'])
        self.assertIn('если не отдавать им должного, они переменятся',rows['265-01'])
        self.assertIn('Абу Абдуллах ибн Маназиль',rows['265-06'])
        self.assertTrue(rows['266-03'].startswith('Люди этого пути говорят:'))
        self.assertEqual(rows['266-03'].count('по большей части'),2)
