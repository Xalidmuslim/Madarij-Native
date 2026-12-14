import json
from pathlib import Path
import unittest

class Volume3Style105To107Test(unittest.TestCase):
    def test_direction_of_habit_and_reform(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('ангелов с разумом, но без страсти',rows['v3-p104-09-ru'])
        self.assertIn('становится его привычкой и на людях',rows['v3-p106-02-ru'])
        self.assertIn('испытывать стыд перед Ним',rows['v3-p107-03-ru'])
        self.assertIn('это Он исправляет, а не ты',rows['v3-p107-03-ru'])
