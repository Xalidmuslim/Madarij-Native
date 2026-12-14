import json
from pathlib import Path
import unittest

class Volume3Style087To089Test(unittest.TestCase):
    def test_printed_reading_and_direction_of_purpose(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('{وَقَالَ لِفِتْيَتِهِ اجْعَلُوا بِضَاعَتَهُمْ فِي رِحَالِهِمْ}',rows['v3-p086-06-ru'])
        self.assertIn('даровали им ещё больше верного руководства',rows['v3-p086-06-ru'])
        self.assertIn('Моя душа! Моя душа!',rows['v3-p089-01-ru'])
        self.assertIn('он разбил их ради Аллаха',rows['v3-p089-02-ru'])
        self.assertIn('ради собственной выгоды',rows['v3-p089-03-ru'])
