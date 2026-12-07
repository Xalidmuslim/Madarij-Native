"""Keep the reading of the light analogy and the two forms of the hadith."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Style508To510(unittest.TestCase):
    def test_source_confirmed_ru(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, snippets in {
            508: ["несут наказание соразмерно своей вине", "большому факелу", "свет перед ними и справа от них"],
            509: ["в том, что человек даёт и в чём отказывает", "удерживает его от причин"],
            510: ["на самом дне Огня", "Огню запрещено коснуться того, кто произносит эти слова", "стираются прегрешения — или: ему прощаются его грехи"],
        }.items():
            for s in snippets:
                self.assertIn(s, text[f"madarij-v1-p{page}-draft"]["ru"])
        self.assertIn("حُطَّت عنه خطاياه ــ أو: غُفِرَتْ له ذنوبُه", text["madarij-v1-p510-draft"]["ar"])
