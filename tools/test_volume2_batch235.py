import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages489490Test(unittest.TestCase):
    def test_return_and_two_readings_follow_print(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p489 = pages["madarij-v2-p489-draft"]
        p490 = pages["madarij-v2-p490-draft"]
        self.assertIn("ей только при воскресении", p489)
        self.assertIn("Абу Салих сказал:", p489)
        self.assertIn("В День воскресения ей скажут это вновь", p489)
        self.assertIn("душа возвращается к Аллаху от творений", p489)
        self.assertIn("и своё довольство, и довольство Аллаха ею", p490)
        self.assertIn("с дозволения своего Господа", p490)
        self.assertIn("употребляется и без дополнения", p490)
        self.assertIn("не относится повеление или запрет", p490)
        self.assertNotIn("которое нельзя изменить", p490)
        self.assertGreaterEqual(len(report["batches"]), 235)
