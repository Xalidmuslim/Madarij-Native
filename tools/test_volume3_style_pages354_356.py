import json
from pathlib import Path
import unittest


class Volume3StylePages354To356Test(unittest.TestCase):
    def test_promised_object_hazards_and_duties(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r['ru'] for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']
        self.assertIn('Если же сделать ничего нельзя', text(354, 2))
        self.assertIn('в стремлении к раскрытию', text(354, 6))
        self.assertIn('в тоске по обещанному', text(354, 6))
        self.assertIn('В тоске по обещанному', text(355, 4))
        self.assertIn('мест, где можно сбиться', text(355, 1))
        self.assertNotIn('запрещённого', text(355, 1))
        self.assertIn('что ему обещали и к чему', text(355, 5))
        self.assertIn('либо не в силах исполнить обязанность, либо небрегут ею', text(356, 6))
        self.assertIn('не удерживают их от этих дел', text(356, 6))
