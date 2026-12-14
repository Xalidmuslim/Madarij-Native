import json
import unittest
from pathlib import Path


class SecurityAndThanksTranslationTest(unittest.TestCase):
    def test_speakers_and_quotation_limits(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('И я не боюсь', text('516-01'))
        self.assertIn('прежде, чем Ты Сам даруешь мне безопасность', text('516-05'))
        self.assertIn('Он включает его в Своё воинство', text('516-07'))
        self.assertIn('أخذناهم بغتة}', text('517-03'))
        self.assertIn('И Аллах — Благодарящий', text('518-03'))
        self.assertIn('Так Муса сказал', text('518-03'))
