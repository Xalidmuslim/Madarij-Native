"""Preserve conditions and the quoted passages in the purification sequence."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck215218Test(unittest.TestCase):
    def test_scope_and_order(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d = (pages[f"madarij-v1-p{n}-draft"] for n in (215,216,217,218))
        self.assertIn("смятение сердца от испуга при пробуждении",a)
        self.assertIn("не заслужил и не приобрёл за какую-либо плату",b)
        self.assertIn("главной из таких мольб",b)
        self.assertIn("Вглядевшись в свой проступок",c)
        self.assertIn("либо из-за тяжести проступка",d)
        self.assertIn("наград",d)
        self.assertIn("дела тела",d)
