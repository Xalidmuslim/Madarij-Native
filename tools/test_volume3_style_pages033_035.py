import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesThirtyThreeToThirtyFiveTest(unittest.TestCase):
    def test_forbearance_not_helplessness(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("утраты достоинства, низости и бессилия", items["v3-p035-01-ru"]["ru"])
        self.assertIn("Всякая выдержка, за которой нет силы", items["v3-p035-02-ru"]["ru"])
        self.assertIn("Кто же сердцем грубее", items["v3-p034-04-ru"]["ru"])
