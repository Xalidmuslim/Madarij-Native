import json
from pathlib import Path
import unittest


class Volume3StylePages348To350Test(unittest.TestCase):
    def test_remembrance_and_attribution(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        rows = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no):
            return rows[f'v3-p{page}-{no:02}-ru']['ru']
        self.assertIn('раб поминает своего Господа', text(348, 2))
        self.assertIn('«поминание Аллаха» здесь означает Коран', text(348, 6))
        self.assertIn('20:125–126', text(349, 4))
        self.assertIn('Аллах ответит', text(349, 4))
        self.assertIn('وكذلك اليوم تنسى}', text(349, 4))
        self.assertIn('Даруй мне душу, находящую покой в Тебе', text(349, 6))
        self.assertIn('покой сердца, который укрепляет подлинная', text(350, 5))
        self.assertIn('следствие сакины', text(350, 4))
