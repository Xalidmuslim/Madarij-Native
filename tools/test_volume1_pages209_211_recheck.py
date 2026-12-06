"""Keep distinct stations, paired conditions, and degree of attainment."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck209211Test(unittest.TestCase):
    def test_scope_and_terms(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c = (pages[f"madarij-v1-p{n}-draft"] for n in (209,210,211))
        self.assertIn("не бывает смиренной покорности",a)
        self.assertIn("остерегается того, от чего боится вреда",a)
        self.assertIn("обращение, смиренную покорность",b)
        self.assertIn("вправе называться благодарным в полном смысле слова",b)
        self.assertEqual(b.count("не находит в нём отрады"),2)
        self.assertIn("насколько недостаёт этих качеств",c)
        self.assertIn("обычных, избранных и избранных из избранных",c)
