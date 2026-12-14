import json
import unittest
from pathlib import Path
class LongingDistinctionTest(unittest.TestCase):
    def test_speakers_and_two_kinds_of_longing(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Такое томление исчезает при встрече.', rows['v3-p435-05-ru'])
        self.assertIn('Оно усиливается при встрече и близости и не исчезает.', rows['v3-p435-05-ru'])
        self.assertIn('пока возлюбленного не было рядом', rows['v3-p435-04-ru'])
        self.assertIn('Смысл: “из томления по Тебе”', rows['v3-p436-04-ru'])
