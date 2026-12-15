import json
import unittest
from pathlib import Path


class DisclosureIsNotExternalAnnihilationTest(unittest.TestCase):
    def test_positions_and_birth_analogy(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('они решили, будто ничто, кроме Аллаха, вообще не существует', text('561-02'))
        self.assertIn('только из восприятия раба', text('562-03'))
        self.assertIn('По их мнению', text('562-04'))
        self.assertIn('а не во внешнем мире', text('562-05'))
        self.assertIn('четыре ступени существования', text('563-02'))
        self.assertIn('В книге «Аз-Зухд» имама Ахмада сообщается', text('563-05'))
