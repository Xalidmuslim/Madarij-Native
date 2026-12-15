import json
import unittest
from pathlib import Path


class FinalArabicCollationTest(unittest.TestCase):
    def test_complete_text_and_distinctions(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('и с ним же нисходят', text('582-01'))
        self.assertIn('словно', text('582-04'))
        self.assertIn('как на возложенную обязанность', text('583-06'))
        self.assertIn('лишь в этом отношении', text('584-02'))
        self.assertIn('срок крайне мал в сравнении со всем временем', text('584-04'))
        self.assertTrue(text('584-05').endswith('Аллах, пречист Он, знает лучше.'))
