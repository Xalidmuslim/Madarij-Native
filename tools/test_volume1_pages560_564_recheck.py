"""Second-reading anchors for the printed author's two distinctions."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOne560To564(unittest.TestCase):
    def test_authorial_distinctions_and_unchanged_quotes(self):
        data, _ = reviewed_corpus()
        rows = {p["id"]:p for c in data["chapters"] for p in c["paragraphs"]}
        a,b,c,d,e = [rows[f"madarij-v1-p{k}-draft"] for k in range(560,565)]
        self.assertIn("ложь по ошибке: речь о том, что сказавший ошибся",a["ru"])
        self.assertIn("“Абу ас-Санабиль сказал неправду”",a["ru"])
        self.assertIn("считается лжецом, даже если его сообщение соответствует действительности",b["ru"])
        self.assertIn("другого воздаяния для них нет",c["ru"])
        self.assertIn("одно не отменяет другого и следует удовлетворить оба права",d["ru"])
        self.assertIn("возмещение не является наказанием за кражу",e["ru"])
        self.assertIn("{إِنَّمَا جَزَاءُ الَّذِينَ يُحَارِبُونَ اللَّهَ}",e["ar"])
