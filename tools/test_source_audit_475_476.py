import unittest

from tools.build_reviewed_bilingual_volume2 import quoted_text, reviewed_corpus


class SourceAudit475476(unittest.TestCase):
    def test_exact_quote_boundaries_and_speakers(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a, b = (pages[f"madarij-v2-p{i}-draft"] for i in (475, 476))
        self.assertIn("покровители неверующих", a)
        self.assertIn("но не ради Него и не на Его пути", a)
        self.assertIn("Доля терпения ради Него у него больше доли терпения с Его помощью", a)
        self.assertEqual(
            quoted_text(a),
            ["«и Тебя одного просим о помощи»",
             "«Сильный верующий лучше слабого верующего и более любим Аллахом»"],
        )
        self.assertEqual(b.split("\n\n")[0], "**Раздел**")
        for marker in (
            "Я слышал, как шейх ислама Ибн Таймийя",
            "Он сказал: что до передаваемого изречения",
            "предание от сынов Исраиля и от Пророка ﷺ оно достоверно не передано",
            "Я говорю:", "Как же можно повелеть то, что не в силах человека?",
            "раб может достичь его собственными усилиями",
        ):
            self.assertIn(marker, b)
        self.assertNotIn("немедленно", b)
