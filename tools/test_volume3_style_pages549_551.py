import json
import unittest
from pathlib import Path


class TimeAndSolaceTest(unittest.TestCase):
    def test_cross_page_continuation_and_exact_context(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('за ними таятся неведомые беды', text('548-04'))
        self.assertIn('Будь сыном своего времени', text('550-02'))
        self.assertIn('заметил огонь со стороны горы ат-Тур', text('551-06'))
        self.assertIn('об этом не говорят словом «آنسه»', text('551-06'))
