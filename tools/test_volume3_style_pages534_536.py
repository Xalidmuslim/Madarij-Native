import json
import unittest
from pathlib import Path


class NarratorsAndCommandsTest(unittest.TestCase):
    def test_speakers_and_protection_of_limiting_clause(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('аль-Джунайд подозвал юношу', text('534-02'))
        self.assertIn('во сне', text('535-01'))
        self.assertIn('семьдесят аятов', text('534-04'))
        self.assertIn('решению о происходящем в мире, которому Он не повелел противодействовать', text('536-06'))
        self.assertIn('Повелению противится страсть, а сообщению', text('536-07'))
