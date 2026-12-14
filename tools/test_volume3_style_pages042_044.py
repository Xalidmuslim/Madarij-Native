import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesFortyTwoToFortyFourTest(unittest.TestCase):
    def test_hadith_boundary_and_directed_striving(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = items["v3-p042-03-ru"]
        self.assertEqual(e["printed_pages"], [42, 43])
        self.assertIn("Нет зависти, кроме как в двух случаях", e["ru"])
        self.assertIn("لا حسدَ إلا في اثنتين", e["ar"])
        self.assertIn("настойчивости в стремлении", items["v3-p043-02-ru"]["ru"])
        self.assertEqual(items["v3-p044-05-ru"]["printed_pages"], [44, 45])
