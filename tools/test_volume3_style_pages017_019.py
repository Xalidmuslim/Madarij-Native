import json
from pathlib import Path
import unittest

P = Path(__file__).resolve().parents[1] / "research/volume3/translation.json"


class VolumeThreePagesSeventeenToNineteenTest(unittest.TestCase):
    def test_compare_outcomes_and_keep_verse_contrast(self):
        items = {e["id"]: e for e in json.loads(P.read_text())["paragraphs"]}
        e = items["v3-p017-03-ru"]
        self.assertEqual(e["printed_pages"], [17, 18])
        self.assertIn("тот, чьего расположения он добивался, разгневается на него", e["ru"])
        self.assertIn("отказаться от меньшего из двух благ", items["v3-p018-03-ru"]["ru"])
        self.assertIn("Пусть живёт то, что между мной и тобой", items["v3-p019-05-ru"]["ru"])
