"""Protect three terms of intention and the self-accounting contrast."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck201204Test(unittest.TestCase):
    def test_journey_and_reckoning(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("путешествии переселения к Аллаху", pages["madarij-v1-p201-draft"])
        self.assertIn("чтобы о нём заговорили", pages["madarij-v1-p202-draft"])
        self.assertNotIn("ночь ночного", pages["madarij-v1-p203-draft"])
        self.assertIn("идёт ему на пользу", pages["madarij-v1-p204-draft"])
