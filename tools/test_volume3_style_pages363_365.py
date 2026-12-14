import json
from pathlib import Path
import unittest

class Volume3StylePages363To365Test(unittest.TestCase):
    def test_not_abandoning_acts_and_boundary_into_366(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r['ru'] for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']
        self.assertIn('Не знаю, имел ли его в виду шейх', text(363, 3))
        self.assertIn('сердце не идёт к Аллаху', text(363, 4))
        self.assertIn('человек продолжает их исполнять', text(364, 3))
        self.assertIn('не привязываясь к ним', text(364, 3))
        self.assertIn('человек будет с тем, кого любит', text(365, 6))
        self.assertIn('Как же щедра эта милость к любящим', text(365, 6))
