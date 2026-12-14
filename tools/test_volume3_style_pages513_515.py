import json
import unittest
from pathlib import Path


class GiverAndGiftTest(unittest.TestCase):
    def test_scoped_gift_and_quoted_threat(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('Щедрости Аллаха и Его милосердию', text('513-05'))
        self.assertIn('считает себя ни в чём не нуждающимся', text('514-05'))
        self.assertIn('Он первым одарил его', text('514-06'))
        self.assertIn('или вы непременно вернётесь в нашу веру', text('515-03'))
        self.assertIn('على الله توكلنا}', text('515-03'))
