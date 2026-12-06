"""Preserve degree of claim and verified verse-reference metadata."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck212214Test(unittest.TestCase):
    def test_degree_and_reference(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c = (pages[f"madarij-v1-p{n}-draft"]["ru"] for n in (212,213,214))
        self.assertIn("Каждому из этих обязательств и каждой обязанности",a)
        self.assertIn("нет сил устремиться",b)
        self.assertIn("как мало было в них искусственности",c)
        self.assertIn("ниспослал Своему Посланнику» [ат-Тауба: 97]",c)
        self.assertIn("не обязателен, но предпочтителен",c)
