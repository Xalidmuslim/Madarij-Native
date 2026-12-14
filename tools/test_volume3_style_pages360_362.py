import json
from pathlib import Path
import unittest

class Volume3StylePages360To362Test(unittest.TestCase):
    def test_attribution_pronouns_and_dependent_endurance(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r['ru'] for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']
        self.assertIn('преданий, передающих слова от имени Аллаха', text(360, 6))
        self.assertIn('только на его устремление', text(360, 6))
        self.assertIn('не отворачивается от этого устремления', text(361, 1))
        self.assertIn('«Безраздельно» здесь означает', text(361, 3))
        self.assertIn('не может сдержать своего порыва', text(361, 3))
        self.assertIn('чему Он даёт пребывать', text(362, 5))
