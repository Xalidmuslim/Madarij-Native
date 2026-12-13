import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2PrintedPages459460Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def page(self, n):
        return self.pages[f"madarij-v2-p{n}-draft"]

    def test_459_keeps_authorial_attribution_and_order(self):
        text = self.page(459)
        self.assertIn("В книге аль-Бухари «Аль-Адаб»", text)
        self.assertIn("«Терпение и великодушие»", text)
        names = ("Мусы ибн Исмаила", "Сувайд", "Абдуллах ибн Убайд ибн Умайр")
        self.assertEqual(list(map(text.index, names)), sorted(map(text.index, names)))
        self.assertNotIn("противники сердца", text)

    def test_459_does_not_append_editors_summary(self):
        text = self.page(459)
        self.assertIn("ступени веры, от первой до последней", text)
        self.assertIn("К этому побуждает великодушие.", text)
        self.assertTrue(text.endswith("К этому побуждает терпение."))

    def test_460_keeps_distinct_objects_and_exact_excerpt_boundary(self):
        text = self.page(460)
        self.assertIn("Прекрасное терпение — без жалоб", text)
        self.assertIn("он стал жаловаться на Меня", text)
        self.assertIn("проявили терпение» (32:24)", text)
        self.assertIn("взялись за главное в деле, и Аллах поставил их во главе", text)
        self.assertTrue(self.page(461).startswith("Говорили: «Лучшее терпение поклоняющихся"))
