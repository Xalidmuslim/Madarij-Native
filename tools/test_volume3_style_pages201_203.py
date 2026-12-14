import json
from pathlib import Path
import unittest

class Volume3Style201To203Test(unittest.TestCase):
    def test_two_readings_and_boundaries_of_comparisons(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Она выше первой отрады',rows['v3-p201-02-ru'])
        self.assertIn('без причиняющей вред беды',rows['v3-p201-02-ru'])
        self.assertIn('на причину или на то',rows['v3-p201-03-ru'])
        self.assertIn('Созерцание и переживание были сильны',rows['v3-p202-10-ru'])
        self.assertIn('مَرَّ السَّحَابِ}',rows['v3-p203-02-ru'])
        self.assertIn('ذَاتَ الشِّمَالِ}',rows['v3-p203-03-ru'])
        self.assertIn('не взяло верх над их разумом',rows['v3-p203-04-ru'])
        self.assertIn('познавший не видит в них оков',rows['v3-p203-08-ru'])
