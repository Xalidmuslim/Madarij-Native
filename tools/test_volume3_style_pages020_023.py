import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesTwentyToTwentyThreeTest(unittest.TestCase):
    def test_choice_is_distinct_from_knowledge_and_refusal(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = items["v3-p023-02-ru"]
        self.assertIn("أو جهِلَه، أو لم يَخْتَرْه", e["ar"])
        self.assertIn("зная об этом или не зная, либо вовсе не сделал такого выбора", e["ru"])
        self.assertEqual(items["v3-p022-03-ru"]["printed_pages"], [22, 23])
        self.assertIn("по собственной власти", items["v3-p022-03-ru"]["ru"])
