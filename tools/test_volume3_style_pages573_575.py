import json
import unittest
from pathlib import Path


class IntentionAndItsSignsTest(unittest.TestCase):
    def test_distinct_goals_and_subjects(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('а высшей цели', text('573-02'))
        self.assertIn('Им словно видно издали', text('573-03'))
        self.assertIn('Благодаря искренности у человека одна цель', text('573-07'))
        self.assertIn('того, что Аллах любит', text('574-04'))
        self.assertIn('видит в себе и других', text('575-02'))
