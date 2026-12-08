"""Accuracy-first Russian style pass, pages 21–23."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class OnePathStyleTest(unittest.TestCase):
    def test_logical_relation_and_prepositional_argument(self):
        corpus,_=reviewed_corpus()
        paragraphs = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for short_id, phrase in (
            ("fatiha-036","соединил все четыре в следующих аятах"),
            ("p021-draft","сочетанием, в котором названо, чей это путь"),
            ("p022-draft","Даже если бы люди попытались пройти по всем дорогам"),
            ("p022-draft","он мог иметь в виду замену одного предлога другим"),
            ("p023-draft","здесь указывает на обязательство"),
            ("p023-draft","путь связан с Аллахом и ведёт к Нему"),
        ):
            with self.subTest(paragraph=short_id):
                self.assertIn(phrase,paragraphs[f"madarij-v1-{short_id}"])
