import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesFourteenToSixteenTest(unittest.TestCase):
    def test_harm_is_to_the_person_making_the_choice(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        self.assertIn("им самим это предпочтение вредит", items["v3-p015-03-ru"]["ru"])
        self.assertIn("а уступивший остаётся без него", items["v3-p015-04-ru"]["ru"])
        e = items["v3-p016-10-ru"]
        self.assertEqual(e["printed_pages"], [16, 17])
        self.assertIn("а высшей её ступени достиг наш Пророк Мухаммад", e["ru"])
