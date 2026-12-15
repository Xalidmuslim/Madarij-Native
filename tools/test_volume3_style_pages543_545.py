import json
import unittest
from pathlib import Path


class ProperTimeTest(unittest.TestCase):
    def test_timing_and_divine_agency(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('вернуть тебе сердце', text('543-02'))
        self.assertIn('Такой-то пришёл как раз вовремя', text('544-04'))
        self.assertIn('Аллах наполняет это время', text('545-03'))
        self.assertIn('Муджахид сказал', text('544-06'))
        self.assertNotIn('из твоего сердца', text('543-01'))
