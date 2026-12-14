import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesSixtySixToSixtyEightTest(unittest.TestCase):
    def test_hadith_variants_and_gift_order(self):
        items={e['id']:e for e in json.loads(P.read_text())['paragraphs']}
        self.assertIn("поясное одеяние",items['v3-p067-03-ru']['ru'])
        self.assertIn("рабыня брала его",items['v3-p067-06-ru']['ru'])
        e=items['v3-p068-06-ru']
        self.assertEqual(e['printed_pages'],[68,69])
        self.assertIn("голяшку или переднюю ножку",e['ru'])
        self.assertIn("переднюю ножку или голяшку",e['ru'])
