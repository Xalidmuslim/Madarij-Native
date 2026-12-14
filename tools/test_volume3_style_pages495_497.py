import json
import unittest
from pathlib import Path


class IntimacyAndDistractionTest(unittest.TestCase):
    def test_speakers_and_excerpt_limits(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('человек на первой ступени привязан', text('496-02'))
        self.assertIn('рассеянность не омрачает его', text('497-02'))
        self.assertIn('ولا شكورا}', text('497-01'))
        self.assertIn('يريدون وجهه}', text('497-01'))
        self.assertIn('وجه ربه الأعلى}', text('497-01'))
        self.assertIn('Ничто не собирает разрозненное', text('497-03'))
        self.assertIn('Третья степень', text('497-05'))
