"""Regression for the source-checked Russian corrections on pp. 343–362."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneRecheckTest(unittest.TestCase):
    def test_eight_verified_russian_corrections(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = {
            344: "Он не оставит его во власти собственной души даже на мгновение",
            346: "искреннее дело и чистое состояние с Аллахом",
            349: "утверждение того, что Он отрицал, и отрицание того, что Он утвердил",
            351: "Он велит ему совершать эти дела",
            356: "тому, что все они охвачены волей, и к единству их источника",
            357: "По этому мнению, эти действия хороши или дурны лишь потому, что они предписаны или запрещены.",
            360: "Мы привели шестьдесят доводов в опровержение этого учения",
            362: "наказание зависит от доведения предписания шариата",
        }
        for page, sentence in expected.items():
            with self.subTest(page=page):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])

    def test_preserve_approved_wording_and_flagged_quotation(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Кому Аллах не даровал света, у того нет света", text["madarij-v1-p350-draft"])
        self.assertIn("полагалась награда, а за дурной — наказание? И следует ли воздаяние",
                      text["madarij-v1-p361-draft"])
