"""Keep p. 480's printed quotation limits and wording on pp. 481–483."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages480To483Test(unittest.TestCase):
    def test_confirmed_quote_boundaries(self):
        data, _ = reviewed_corpus()
        ps = {p["id"]: p for c in data["chapters"] for p in c["paragraphs"]}
        p = ps["madarij-v1-p480-draft"]
        self.assertIn("{كَفَّرَ عَنْهُمْ سَيِّئَاتِهِمْ} [محمد: 2]", p["ar"])
        self.assertIn("{لِيُكَفِّرَ اللَّهُ عَنْهُمْ أَسْوَأَ الَّذِي عَمِلُوا} [الزمر: 35]", p["ar"])
        self.assertIn("«Чтобы Аллах искупил им худшее из того, что они совершили»", p["ru"])
        self.assertEqual(ps[p["id"] + "-editor-note-01"]["role"], "editor_note")

    def test_preserve_subjects_and_distinct_interpretations(self):
        data, _ = reviewed_corpus()
        rs = {p["id"]: p["ru"] for c in data["chapters"] for p in c["paragraphs"]}
        self.assertIn("грехов, которые их окружают", rs["madarij-v1-p481-draft"])
        self.assertIn("Аллах затем отклонил их сердца", rs["madarij-v1-p482-draft"])
        self.assertIn("в ответе на условие заключён смысл повеления", rs["madarij-v1-p483-draft"])
        self.assertIn("И покаяние, и возвращение обращены к Аллаху", rs["madarij-v1-p483-draft"])
