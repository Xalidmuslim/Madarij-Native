"""Preserve limits of rational knowledge and the object of ghayra."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck193196Test(unittest.TestCase):
    def test_return_and_protecting_truth(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("разумом можно постичь само воскресение и воздаяние", pages["madarij-v1-p193-draft"])
        self.assertIn("тем ревностнее оберегает истину", pages["madarij-v1-p195-draft"])
        self.assertIn("кому даровал наставление", pages["madarij-v1-p196-draft"])
