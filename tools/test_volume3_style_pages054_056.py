import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesFiftyFourToFiftySixTest(unittest.TestCase):
    def test_striving_and_distinct_ninth_view(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("ослабят врага и умерят его пыл", items["v3-p054-05-ru"]["ru"])
        self.assertIn("награда за это уже гарантирована ему Аллахом", items["v3-p055-04-ru"]["ru"])
        self.assertEqual(items["v3-p055-06-ru"]["printed_pages"], [55,56])
        self.assertIn("созерцание милости", items["v3-p056-04-ru"]["ru"])
        self.assertEqual(items["v3-p056-06-ru"]["printed_pages"], [56,57])
