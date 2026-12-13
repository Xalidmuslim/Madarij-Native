import unittest

from build_reviewed_bilingual_volume2 import reviewed_corpus


class Scan461462Test(unittest.TestCase):
    def test_complaint_direction_and_a_single_cross_page_definition(self):
        data, _ = reviewed_corpus()
        paragraphs = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        p461 = paragraphs["madarij-v2-p461-draft"]
        p462 = paragraphs["madarij-v2-p462-draft"]
        self.assertIn("жалоба *на Аллаха*, а не жалоба *Аллаху*", p461)
        self.assertIn("тому, кто тебя не милует?", p461)
        self.assertNotIn("подобно Ему", p461)
        self.assertEqual((p461 + p462).count("сдерживать язык от жалоб"), 1)
        self.assertIn("сдерживать язык от жалоб", p461)
        self.assertIn("кроме как с Аллахом.", p462)
        self.assertIn("если бы не было отчуждения", p462)
        self.assertNotIn("созерцанию Божественной помощи", p462)
