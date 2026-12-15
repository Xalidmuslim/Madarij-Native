import json
import unittest
from pathlib import Path


class LordshipAndCertaintyTest(unittest.TestCase):
    def test_speakers_and_analogy(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('сохранил после его исчезновения', text('579-03'))
        self.assertIn('горчичное зёрнышко рядом с горами мира', text('579-07'))
        self.assertIn('Муса сказал', text('580-03'))
        self.assertIn('так ясно, словно видит это воочию', text('581-04'))
        self.assertIn('словно видит Аллаха', text('581-07'))
