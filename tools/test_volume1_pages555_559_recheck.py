"""Source boundaries and reasoning on printed 555–559."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOne555To559(unittest.TestCase):
    def test_context_and_printed_quote_end(self):
        data, _ = reviewed_corpus()
        rows = {p["id"]:p for c in data["chapters"] for p in c["paragraphs"]}
        a,b,c,d,e = [rows[f"madarij-v1-p{k}-draft"] for k in range(555,560)]
        self.assertIn("без разбора отвергать сообщение и свидетельство",a["ru"])
        self.assertIn("один или два раза",a["ru"])
        self.assertIn("нарушению повеления",b["ru"])
        self.assertIn("Именно когда раб воплощает богобоязненность",c["ru"])
        self.assertIn("وَأَنَا التَّوَّابُ الرَّحِيمُ}",d["ar"])
        self.assertIn("Принимающий покаяние, Милующий",d["ru"])
        self.assertIn("право человека, на которого навлекли позор",e["ru"])
        self.assertIn("намеренная ложь и ложь по ошибке",e["ru"])
