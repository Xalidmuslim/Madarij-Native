import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "research/volume3/translation.json"
A = ROOT / "app/src/main/assets/volume3-draft.json"


class VolumeThreePagesFourToSixTest(unittest.TestCase):
    def test_exact_arabic_and_revised_comparisons(self):
        words = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = words["v3-p004-03-ru"]
        self.assertIn("ويُبقي له شيئًا", e["ar"])
        self.assertIn("оставив себе что-то", e["ru"])
        self.assertIn("желать такого же удела", words["v3-p005-02-ru"]["ru"])
        self.assertIn("щедрость в распоряжении своим высоким положением", A.read_text())
