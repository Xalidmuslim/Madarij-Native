import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "research/volume3/translation.json"


class VolumeThreePagesTwentyFourToTwentySixTest(unittest.TestCase):
    def test_translation_keeps_print_and_flags_attribution_separately(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("В обоих «Сахихах»", items["v3-p024-07-ru"]["ru"])
        self.assertIn("Хишам ибн Хаким", items["v3-p024-07-ru"]["ru"])
        e = items["v3-p025-08-ru"]
        self.assertEqual(e["printed_pages"], [25, 26])
        self.assertIn("изнурять их требованиями", e["ru"])
        log = (ROOT / "research/editorial/volume3/STYLE_PROGRESS.md").read_text()
        self.assertIn("Открытое расхождение, стр. 24, v3-p024-07-ru", log)
        self.assertIn("sunnah.com/muslim:746a", log)
