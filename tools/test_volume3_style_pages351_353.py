import json
from pathlib import Path
import unittest


class Volume3StylePages351To353Test(unittest.TestCase):
    def test_agent_direction_and_two_decrees(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']['ru']
        self.assertIn('враг бежал от него', text(351, 5))
        self.assertNotIn('он убежал от врага', text(351, 5))
        self.assertIn('сильнее предполагает сакину', text(352, 4))
        self.assertIn('сакина предполагает туманину', text(352, 4))
        self.assertIn('не исчерпывает его', text(353, 2))
        self.assertIn('религиозном установлении и в Его предопределении', text(353, 3))
        self.assertIn('ясного понимания обоих решений', text(353, 3))
