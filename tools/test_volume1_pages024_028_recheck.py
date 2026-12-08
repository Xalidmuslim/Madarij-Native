"""Accuracy-first Russian style pass, pages 24–28."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class PrepositionAndMeaningTest(unittest.TestCase):
    def test_russian_context_does_not_add_a_claim(self):
        corpus,_=reviewed_corpus()
        paragraphs = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for number, phrase in (
            (24,"идущий по этому пути уже находится на верном руководстве и истине, одновременно двигаясь к Всевышнему Аллаху"),
            (26,"ближе к смыслу Корана"),
            (27,"такое опущение не принято, и без этих слов подразумеваемое не стало бы понятным само собой"),
            (28,"устанавливать и служить ему"),
            (28,"наставление во благо и руководство"),
        ):
            with self.subTest(page=number):
                self.assertIn(phrase,paragraphs[f"madarij-v1-p{number:03}-draft"])
