import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "research/volume3/translation.json"


class VolumeThreePagesSevenToTenTest(unittest.TestCase):
    def test_cross_page_hadiths_keep_their_anchors(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        first = items["v3-p007-05-ru"]
        self.assertEqual(first["printed_pages"], [7, 8])
        self.assertIn("هو الطَّهور ماؤه، الحلُّ مَيتتُه", first["ar"])
        self.assertIn("то, что в нём умерло, дозволено в пищу", first["ru"])
        self.assertIn("если Аллах не даст плодов", items["v3-p008-02-ru"]["ru"])
        second = items["v3-p009-05-ru"]
        self.assertEqual(second["printed_pages"], [9, 10])
        self.assertIn("Я отдал им свою честь как милостыню", second["ru"])
