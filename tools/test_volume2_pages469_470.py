import unittest

from tools.build_reviewed_bilingual_volume2 import quoted_text, reviewed_corpus


class Volume2Pages469470Test(unittest.TestCase):
    def setUp(self):
        corpus, _ = reviewed_corpus()
        self.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def test_exact_conditions_and_print_seam(self):
        p469 = self.pages["madarij-v2-p469-draft"]
        p470 = self.pages["madarij-v2-p470-draft"]
        self.assertIn("«Постоянно соблюдать его, оберегать искренность в нём и улучшать его посредством знания»", quoted_text(p469))
        self.assertIn("перечисляя благодеяния и вспоминая прежние милости", p469)
        self.assertTrue(p469.endswith("Никто не решается перенести тяготу сейчас"))
        self.assertTrue(p470.startswith("иначе как ради плода, который получит позже."))

    def test_direct_simile_and_no_added_gloss(self):
        p470 = self.pages["madarij-v2-p470-draft"]
        poem, = quoted_text(p470)
        self.assertIn("В глазах малого и малое вырастает,\nА в глазах великого и великое становится малым", poem)
        self.assertIn("надежда сильна и человек уверен", p470)
        self.assertTrue(p470.endswith("становится понятен смысл Его имени Аль-Латыф."))
