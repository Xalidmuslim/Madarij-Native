"""Arguments of both views on 576–581 with the original attribution."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOne576To581(unittest.TestCase):
    def test_argument_distinctions_and_quote(self):
        v, _ = reviewed_corpus()
        r = {p["id"]:p for c in v["chapters"] for p in c["paragraphs"]}
        a,b,c,d,e,f = [r[f"madarij-v1-p{n}-draft"] for n in range(576,582)]
        self.assertIn("Если человек не выполнил одно из этих двух требований, второе остаётся в силе.",a["ru"])
        self.assertIn("“Если я повелел вам что-либо, исполняйте из этого то, что можете”.",a["ru"])
        self.assertIn("пока человек не поспешит исполнить её после срока",b["ru"])
        self.assertIn("Сторонники другого мнения сказали:",c["ru"])
        self.assertIn("для неё установлены и начало, и конец",d["ru"])
        self.assertIn("пропуск исправляется совершением молитвы в другое время",e["ru"])
        self.assertIn("если каждое из них обязательно, предписано и служит условием",f["ru"])
