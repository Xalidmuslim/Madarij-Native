"""Accuracy-first Russian style pass, pages 24–28."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class DivineActsAndRelianceTest(unittest.TestCase):
    def test_russian_context_does_not_add_a_claim(self):
        corpus,_=reviewed_corpus()
        paragraphs = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for number, phrase in (
            (30,"Все Его деяния несут пользу и исполнены мудрости"),
            (31,"не отдаст меня вам и не оставит без попечения"),
        ):
            with self.subTest(page=number):
                self.assertIn(phrase,paragraphs[f"madarij-v1-p{number:03}-draft"])
