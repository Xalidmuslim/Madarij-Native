import json
import unittest
from pathlib import Path


class KnowledgeAndFollowingTest(unittest.TestCase):
    def test_limit_to_revelation_and_full_reckoning(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('подчинено Писанию и Сунне', text('567-05'))
        self.assertIn('Коран наизусть', text('567-05'))
        self.assertIn('поклоняться одному Аллаху и следовать Посланнику', text('569-03'))
        self.assertIn('сполна воздаёт ему по его счёту', text('569-05'))
        self.assertNotIn('والذين كفروا أعمالهم', text('569-05'))
