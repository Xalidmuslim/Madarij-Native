import json
import unittest
from pathlib import Path


class HopeAndStateTest(unittest.TestCase):
    def test_no_exchange_and_two_routes(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('будто ты отдал что-то взамен', text('552-04'))
        self.assertIn('Эту защиту привлёк истинный страх', text('552-06'))
        self.assertIn('Духовное состояние своей силой', text('554-05'))
        self.assertIn('на основе знания, обращаясь к состоянию', text('554-07'))
        self.assertIn('Таково содержание его слов', text('554-07'))
        self.assertNotIn('إن عذاب ربك كان محذورا', text('553-03'))
