import json
import unittest
from pathlib import Path

class Volume3Pages381To383(unittest.TestCase):
    def test_two_directions_and_quoted_attribution(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Так он с помощью Аллаха, ради Аллаха и с Аллахом', rows['v3-p381-03-ru'])
        self.assertIn('человек полюбил Аллаха', rows['v3-p382-01-ru'])
        self.assertIn('Аллах любит его', rows['v3-p382-01-ru'])
        self.assertIn('Он любит их, а они любят Его', rows['v3-p383-04-ru'])
        self.assertIn('по их мнению, рабы любят Его лишь ради', rows['v3-p383-05-ru'])
        self.assertTrue(rows['v3-p383-08-ru'].startswith('Они говорят:'))
