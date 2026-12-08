"""Preserve conditions and the printed grammatical argument."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck152155Test(unittest.TestCase):
    def test_conditions_and_exact_predicates(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page,expected in [
            (152,"кто отдаёт предпочтение чьим-либо словам и решениям, повинуется этому человеку и ищет его довольства"),
            (153,"и причиняет ему вред, то он относится к несправедливым, преступающим границы."),
            (154,"Обязанность совершать предписанные дела сердца строже, чем обязанность совершать предписанные дела тела"),
            (155,"первая фраза говорит, что все, кто на небесах и на земле, — Его рабы и принадлежат Ему."),
        ]:
            with self.subTest(page=page):
                self.assertIn(expected,pages[f"madarij-v1-p{page}-draft"])
