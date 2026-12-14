import json
from pathlib import Path
import unittest


class Volume3StylePages342To344Test(unittest.TestCase):
    def test_self_reckoning_and_source_boundaries(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']['ru']
        self.assertIn('от степени веры к степени ихсана', text(342, 8))
        self.assertIn('وما نزل من الحق}', text(342, 7))
        self.assertIn('к этому знанию', text(343, 7))
        self.assertIn('Чего я хотел этим?', text(344, 2))
        self.assertIn('да будет доволен им Аллах', text(344, 2))
        self.assertNotIn('Чего ты этим хотела?', text(344, 2))
        self.assertIn('и его время', text(344, 4))
        self.assertIn('является целью сама по себе', text(344, 5))
