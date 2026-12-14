import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesThirtyToThirtyTwoTest(unittest.TestCase):
    def test_strong_contrast_and_misplaced_humility(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("А самые ненавистные мне", items["v3-p030-02-ru"]["ru"])
        self.assertIn("терпении, воздержанности, мужестве и справедливости", items["v3-p031-05-ru"]["ru"])
        a = items["v3-p032-06-ru"]
        self.assertEqual(a["printed_pages"], [32, 33])
        self.assertIn("проявлять смирение там, где следует хранить достоинство", a["ru"])
