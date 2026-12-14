import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesTwentySevenToTwentyNineTest(unittest.TestCase):
    def test_difference_between_argument_and_quarrelling(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        hadith = items["v3-p029-05-ru"]
        self.assertEqual(hadith["printed_pages"], [29, 30])
        self.assertIn("кто оставит препирательство, даже будучи правым", hadith["ru"])
        self.assertIn("то, в чём душа находит покой", items["v3-p028-02-ru"]["ru"])
        a = items["v3-p027-02-ru"]["ru"]
        self.assertIn("Ни об одном моём поступке", a)
        self.assertIn("о том, чего я не сделал", a)
