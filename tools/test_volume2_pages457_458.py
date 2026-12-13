import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Volume2PrintedPages457458Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def page(self, n):
        return self.pages[f"madarij-v2-p{n}-draft"]

    def test_457_preserves_wording_and_boundaries(self):
        text = self.page(457)
        self.assertIn("удостоились того, что Аллах с ними", text)
        self.assertIn("несите стражу» (3:200)", text)
        self.assertEqual(text.count("Вот это и есть несение стражи") + text.count("вот это и есть несение стражи"), 2)
        self.assertIn("множеством шагов к мечетям", text)
        self.assertIn("проявляйте стойкость с помощью Аллаха и несите стражу с Аллахом", text)

    def test_458_restores_three_distinct_consequences(self):
        text = self.page(458)
        self.assertIn("не овладел им, не разрушил его и не привёл его в расстройство", text)
        self.assertNotIn("беспечностью", text)
        self.assertIn("в земле врагов", text)

    def test_458_keeps_separate_sayings_without_extending_page(self):
        text = self.page(458)
        self.assertIn("терпение вдали от Аллаха — отчуждение", text)
        self.assertIn("терпение в Аллахе — испытание", text)
        self.assertTrue(text.endswith("в испытаниях — облегчение."))
        self.assertTrue(self.page(459).startswith("Говорили: «Состояние раба с Аллахом"))
