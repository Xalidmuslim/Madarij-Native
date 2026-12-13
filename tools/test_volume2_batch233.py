import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2ContentmentPages485486Test(unittest.TestCase):
    def test_definitions_and_attribution_follow_printed_arabic(self):
        corpus, report = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p485 = pages["madarij-v2-p485-draft"]
        p486 = pages["madarij-v2-p486-draft"]
        self.assertIn("решимость быть довольным", p485)
        self.assertEqual(p485.count("\n\nГоворили:"), 5)
        self.assertNotIn("самовольного", p485)
        self.assertEqual(p485.count("оставляет негодование"), 1)
        self.assertIn("нет такого достоинства, чтобы оспаривать", p486)
        self.assertNotIn("хрупким", p486)
        self.assertIn("Аллах им отвёл и даровал", p486)
        self.assertIn("поставил искателю условие: войти в довольство", p486)
        self.assertIn("О душа, обретшая покой! Вернись к своему Господу довольной и снискавшей довольство", p486)
        self.assertGreaterEqual(len(report["batches"]), 233)
