import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesThirtyNineToFortyOneTest(unittest.TestCase):
    def test_reference_and_order_of_thought(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("Заккум едят обитатели Огня", items["v3-p039-02-ru"]["ru"])
        self.assertIn("накрыть её, пройти поверх и оставить позади", items["v3-p040-03-ru"]["ru"])
        self.assertIn("служит причиной успеха и победы", items["v3-p041-02-ru"]["ru"])
