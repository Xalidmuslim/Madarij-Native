"""Preserve the scope of the cited Qur'anic excerpt and reported doctrine."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Argument140142Test(unittest.TestCase):
    def test_wisdom_and_verse_ending(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        with self.subTest("wisdom refers back to God"):
            self.assertIn("не ради мудрости, которая относилась бы к Нему Самому.",
                          pages["madarij-v1-p140-draft"]["ru"])
        with self.subTest("complete as printed"):
            q = pages["madarij-v1-p142-draft"]
            self.assertIn("«Лишь терпеливым их награда будет дана сполна без счёта» [аз-Зумар, 39:10]", q["ru"])
            self.assertIn("{إِنَّمَا يُوَفَّى الصَّابِرُونَ أَجْرَهُمْ بِغَيْرِ حِسَابٍ}", q["ar"])
