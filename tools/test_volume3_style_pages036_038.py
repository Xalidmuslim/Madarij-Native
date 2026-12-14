import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesThirtySixToThirtyEightTest(unittest.TestCase):
    def test_examples_keep_direction_and_cause(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("не проявляли своей силы", items["v3-p036-04-ru"]["ru"])
        self.assertIn("на землю, пригодную для выращивания растений", items["v3-p038-02-ru"]["ru"])
        e = items["v3-p038-03-ru"]
        self.assertEqual(e["printed_pages"], [38, 39])
        self.assertIn("то, что ему противостоит", e["ru"])
