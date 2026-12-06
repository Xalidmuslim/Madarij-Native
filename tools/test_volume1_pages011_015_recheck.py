"""Accuracy-first Russian style pass with reader-facing checks."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class FatihaStyleTest(unittest.TestCase):
    def test_context_retains_meaning_and_rhetorical_order(self):
        corpus,_=reviewed_corpus()
        paragraphs = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for short_id, phrase in (
            ("opening-017", "верой совершенствует свою способность познавать"),
            ("opening-017", "Здесь истина состоит в вере и праведных делах"),
            ("fatiha-006", "предоставлять Свои творения самим себе"),
            ("fatiha-007", "Второе доказательство следует"),
            ("fatiha-008", "Третье доказательство следует"),
            ("fatiha-009", "Четвёртое доказательство следует"),
            ("fatiha-009", "На этом основании в тот День праведные будут приведены"),
            ("fatiha-010", "Пятое доказательство следует"),
            ("fatiha-010", "приравнивает неверие в Своего посланника к неверию в Него Самого"),
            ("fatiha-011", "Шестое доказательство следует"),
            ("fatiha-017", "прям, ведёт к цели, короток"),
            ("fatiha-018", "тем дальше по ней до цели"),
        ):
            with self.subTest(paragraph=short_id):
                self.assertIn(phrase, paragraphs[f"madarij-v1-{short_id}"])
