import unittest

from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class SourceAudit473474(unittest.TestCase):
    def test_choice_necessity_and_the_objectors_words_stay_distinct(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a, b = (pages[f"madarij-v2-p{i}-draft"] for i in (473, 474))
        for marker in (
            "что вызывает Его гнев", "нежелательно или дозволено",
            "поставил это на третью ступень", "по собственному выбору",
            "Ибрахима, Мусы и Нуха", "не вследствие его поступков",
            "Исмаила, предназначенного к закланию", "его отца Ибрахима",
        ):
            self.assertIn(marker, a)
        for marker in (
            "на Него уповают", "Если ты скажешь:", "терпит он не ради Аллаха",
            "«Слабейшее терпение — ради Аллаха».\n\nОтвет таков",
            "стремится к Лику Аллаха", "оставления без помощи",
            "чего Аллах желает от него в религии",
        ):
            self.assertIn(marker, b)
        self.assertNotIn("Четвёртая", b)
