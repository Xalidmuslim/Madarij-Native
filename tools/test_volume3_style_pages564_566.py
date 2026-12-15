import json
import unittest
from pathlib import Path


class EaseIsNotAbandonmentTest(unittest.TestCase):
    def test_external_acts_and_qualified_disappearance(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('исполняет свои дела самым совершенным образом', text('564-09'))
        self.assertIn('Отступивший от истины понимает это иначе', text('565-01'))
        self.assertIn('в сравнении с бытием Господа', text('565-06'))
        self.assertIn('по модели مُفْتَعَل', text('566-04'))
        self.assertIn('وإنهم عندنا لمن المصطفين الأخيار', text('566-03'))
