import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2PrintedPages455456Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, cls.report = reviewed_corpus()
        cls.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def page(self, n):
        return self.pages[f"madarij-v2-p{n}-draft"]

    def test_p455_preserves_anonymous_definitions_and_does_not_add_separation(self):
        text = self.page(455)
        self.assertIn("Но когда речь о тебе, оно неуместно", text)
        self.assertIn("И говорили: «Терпение — не жаловаться»", text)
        self.assertNotIn("в разлуке", text)
        self.assertNotIn("неподобающую", text)

    def test_p456_preserves_poem_and_distinct_degrees(self):
        text = self.page(456)
        self.assertTrue(text.startswith("«Буду терпеть"))
        self.assertIn("погибну от скорби", text)
        self.assertIn("терпение погубит меня", text)
        self.assertIn("у терпения пять степеней", text)
        self.assertIn("приобрёл терпение и исполнился им", text)
        self.assertIn("чьё терпение сильнее терпения других", text)

    def test_dialogue_and_page_boundary(self):
        text = self.page(456)
        self.assertIn("Так какое же?", text)
        self.assertIn("едва не лишился жизни", text)
        self.assertIn("не делать различия между благоденствием и испытанием", text)
        self.assertTrue(text.endswith("чувствуя тяжесть испытания»."))
        self.assertTrue(self.page(457).startswith("Абу Али ад-Даккак"))
