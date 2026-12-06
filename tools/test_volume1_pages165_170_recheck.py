"""Keep the edition's printed boundaries and verbs of fear distinct."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck165170Test(unittest.TestCase):
    def test_printed_quotes_and_two_degrees(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        p=pages["madarij-v1-p168-draft"]
        for ar in (
            "{وَمَا أُمِرُوا إِلَّا لِيَعْبُدُوا اللَّهَ مُخْلِصِينَ لَهُ الدِّينَ}",
            "{فَادْعُوا اللَّهَ مُخْلِصِينَ لَهُ الدِّينَ}",
            "{فَلَا تَخَافُوهُمْ وَخَافُونِي}",
            "{فَلَا تَخْشَوُا النَّاسَ وَاخْشَوْنِي}",
        ):
            self.assertIn(ar,p["ar"])
        self.assertNotIn("будучи ханифами",p["ru"])
        self.assertIn("искренне посвящая Ему религию» [Гафир",p["ru"])
        self.assertIn("обязательная мера, которой достигают люди правой стороны",pages["madarij-v1-p166-draft"]["ru"])
