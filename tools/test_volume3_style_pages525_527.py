import json
import unittest
from pathlib import Path


class OptionalDeedsAndObedienceTest(unittest.TestCase):
    def test_scoped_comparison_and_quoted_objection(self):
        rows = {r['id']: r for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']['ru']
        self.assertIn('добровольные дела приносят больше пользы', text('525-03'))
        self.assertIn('собранностью их не заменить', text('525-03'))
        self.assertIn('намерение и стремление возместят', text('526-02'))
        self.assertIn('Под достижением он понимает', text('527-03'))
        self.assertIn('он не оставляет ничего из послушания', text('527-05'))
        self.assertIn('что царь любит', text('527-05'))
