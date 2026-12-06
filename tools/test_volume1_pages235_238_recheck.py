"""Preserve original 55:26 bounds and attribution of the reported doctrine."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck235238Test(unittest.TestCase):
    def test_scopes_and_full_ayah(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d = (pages[f"madarij-v1-p{n}-draft"] for n in (235,236,237,238))
        self.assertIn("{كُلُّ مَنْ عَلَيْهَا فَانٍ} [الرحمن: 26]",a["ar"])
        self.assertNotIn("{(25) كُلُّ مَنْ عَلَيْهَا}",a["ar"])
        self.assertIn("«Всякий, кто на ней, погибнет»",a["ru"])
        self.assertIn("созерцании этого предопределения",a["ru"])
        self.assertIn("Сами же повеления и запреты считают обманом",b["ru"])
        self.assertIn("эти сущности различны сами по себе",c["ru"])
        self.assertIn("то, за что человека не винят",d["ru"])
