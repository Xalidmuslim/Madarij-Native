"""Authorial category and order anchored to pages 571–575."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOne571To575(unittest.TestCase):
    def test_reasoning_and_authorial_order(self):
        v, _ = reviewed_corpus()
        rows = {p["id"]:p for c in v["chapters"] for p in c["paragraphs"]}
        a,b,c,d,e = [rows[f"madarij-v1-p{n}-draft"] for n in range(571,576)]
        self.assertIn("называет качество при опущенном слове",a["ru"])
        self.assertIn("Эти запреты не снимаются ни при каких обстоятельствах",b["ru"])
        self.assertIn("через него он получит то, в чём нуждается",c["ru"])
        self.assertIn("Ведь такая ложь включает высказывание об Аллахе",d["ru"])
        self.assertIn("не может ни исполнить её, ни исправить упущенное, а затем покаялся",e["ru"])
        self.assertIn("“Кто проспал молитву или забыл её, пусть совершит её, когда вспомнит”.",e["ru"])
