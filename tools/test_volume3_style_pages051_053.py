import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"

class VolumeThreePagesFiftyOneToFiftyThreeTest(unittest.TestCase):
    def test_views_are_counted_as_printed_and_gifts_are_not_reversed(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("с десяти сторон", items["v3-p051-02-ru"]["ru"])
        self.assertIn("Аллах лишь прибавляет рабу почёта", items["v3-p052-02-ru"]["ru"])
        self.assertEqual(items["v3-p052-05-ru"]["printed_pages"], [52, 53])
        self.assertIn("ради любимого", items["v3-p053-02-ru"]["ru"])
        self.assertIn("стёр их из своей книги дел", items["v3-p053-04-ru"]["ru"])
        self.assertEqual(items["v3-p053-06-ru"]["printed_pages"], [53, 54])
