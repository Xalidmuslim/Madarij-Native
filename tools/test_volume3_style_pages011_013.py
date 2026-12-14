import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "research/volume3/translation.json"


class VolumeThreePagesElevenToThirteenTest(unittest.TestCase):
    def test_speaker_and_printed_boundaries(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = items["v3-p012-02-ru"]
        self.assertIn("إن لم أُعطِك", e["ar"])
        self.assertIn("Предопределение словно говорит", e["ru"])
        self.assertIn("Если я не дал тебе имущества", e["ru"])
        self.assertIn("по своему выбору отдать преимущество ему", items["v3-p012-05-ru"]["ru"])
        self.assertEqual(items["v3-p013-07-ru"]["printed_pages"], [13, 14])
