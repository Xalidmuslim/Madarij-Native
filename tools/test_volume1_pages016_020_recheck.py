"""Accuracy-first Russian style pass, pages 16–20."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class FatihaThreeGroupsTest(unittest.TestCase):
    def test_literal_russian_does_not_obscure_the_argument(self):
        corpus,_=reviewed_corpus()
        paragraphs = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for number, phrase in (
            (20,"Восьмое доказательство следует"),
            (21,"не следовал верному руководству в делах, а на заблудшего пал гнев, потому что он не обладал знанием"),
            (24,"такое различие между людьми видно на деле"),
            (28,"благодеяние в полном смысле слова"),
            (28,"даруется людям веры"),
            (30,"через него благо доходит до получателя"),
            (32,"краткое обозначение каждой из трёх групп"),
            (34,"заблудшие названы по самому действию, которое стало причиной их воздаяния: они сбились с пути"),
        ):
            with self.subTest(paragraph=number):
                self.assertIn(phrase,paragraphs[f"madarij-v1-fatiha-{number:03}"])
