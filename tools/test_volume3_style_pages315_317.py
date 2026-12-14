import json
from pathlib import Path
import unittest


class Volume3Style315To317Test(unittest.TestCase):
    def test_prayers_remain_separate_and_faith_is_planted(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('нет божества, кроме Тебя». «О Аллах!', rows['315-02'])
        self.assertIn('Он восхваляет Аллаха и просит Его', rows['315-02'])
        self.assertIn('не из знания и твёрдой уверенности', rows['316-07'])
        self.assertIn('пожинают как плод посаженной веры', rows['317-02'])
        self.assertIn('одним из плодов веры станет такая проницательность', rows['317-03'])
        self.assertIn('„сарийя“', rows['317-09'])
