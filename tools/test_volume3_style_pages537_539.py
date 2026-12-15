import json
import unittest
from pathlib import Path


class DecreeAndReligiousCommandsTest(unittest.TestCase):
    def test_two_wills_and_authorial_response(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('Отступившие от веры сказали', text('537-02'))
        self.assertIn('это отступление от веры', text('539-04'))
        self.assertIn('оставил все три степени порицания', text('538-01'))
        self.assertIn('что происходит в мире, другой', text('539-03'))
        self.assertIn('что Он предписывает в религии', text('539-03'))
