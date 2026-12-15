import json
import unittest
from pathlib import Path


class ProperResignationTest(unittest.TestCase):
    def test_present_time_and_resignation_conditions(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('наполнить это время', text('546-04'))
        self.assertIn('без связанного с этим повеления или запрета', text('547-04'))
        self.assertIn('Если же человек пренебрегает этими требованиями', text('547-05'))
        self.assertIn('ему подобает совершать дополнительные поклонения', text('547-06'))
        self.assertIn('усердно исполняют повеления', text('548-02'))
        self.assertIn('не полагаясь на эти дела', text('548-02'))
