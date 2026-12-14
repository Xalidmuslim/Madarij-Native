import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ID = "v3-p003-05-ru"
REVISED = "Вот в чём щедрость: не желать того, что есть у людей. Такая щедрость выше щедрости дающего."


class VolumeThreePage003Test(unittest.TestCase):
    def test_comparison_in_translation_and_reader(self):
        src = json.loads((ROOT / "research/volume3/translation.json").read_text())
        asset = (ROOT / "app/src/main/assets/volume3-draft.json").read_text()
        p = next(p for p in src["paragraphs"] if p["id"] == ID)
        self.assertEqual(p["source_ids"], ["v3-p003-05"])
        self.assertEqual(p["printed_pages"], [3])
        self.assertTrue(p["ru"].startswith(REVISED))
        self.assertIn(REVISED, asset)
