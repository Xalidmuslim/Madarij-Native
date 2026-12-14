import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesFortyEightToFiftyTest(unittest.TestCase):
    def test_three_prerequisites_and_condition_in_attributed_reply(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("лишь благодаря трём вещам", items["v3-p049-01-ru"]["ru"])
        self.assertIn("пребывать с тем, кого любит", items["v3-p049-05-ru"]["ru"])
        e=items["v3-p050-06-ru"]
        self.assertEqual(e["printed_pages"], [50, 51])
        self.assertIn("Если ты поступил несправедливо", e["ru"])
        self.assertIn("когда религиозный закон велит", e["ru"])
