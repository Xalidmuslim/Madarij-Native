import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages493494Test(unittest.TestCase):
    def test_devotion_and_three_signs_keep_authorial_distinctions(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p493 = pages["madarij-v2-p493-draft"]
        p494 = pages["madarij-v2-p494-draft"]
        self.assertIn("не довольствуются Им одним как Покровителем", p493)
        self.assertIn("Его приближённым — одно, а брать себе покровителя помимо Него — другое", p493)
        self.assertIn("и оно относится к полноте довольства Аллахом как Господом", p493)
        self.assertIn("поклонение соединяет любовь и смирение", p494)
        self.assertIn("Тебе одному мы поклоняемся и Тебя одного просим о помощи", p494)
        self.assertIn("опережать в сердце всякую другую любовь", p494)
        self.assertIn("одолевать всякую другую любовь", p494)
        self.assertIn("следовать за любовью к Нему", p494)
        self.assertIn("вследствие повиновения Ему", p494)
        self.assertNotIn("поклонение соединяет любовь и смирение", p493)
        self.assertGreaterEqual(len(report["batches"]), 237)
