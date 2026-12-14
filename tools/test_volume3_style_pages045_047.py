import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesFortyFiveToFortySevenTest(unittest.TestCase):
    def test_acquired_character_and_the_limits_of_self_discipline(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = items["v3-p045-03-ru"]
        self.assertEqual(e["printed_pages"], [45, 46])
        self.assertIn("не они внушают его сердцам", e["ru"])
        self.assertIn("которым не учили посланники", items["v3-p046-02-ru"]["ru"])
        self.assertIn("пока это не станет его второй натурой", items["v3-p047-01-ru"]["ru"])
        self.assertIn("и предопределение", items["v3-p047-02-ru"]["ru"])
        self.assertEqual(items["v3-p047-05-ru"]["printed_pages"], [47, 48])
