"""Preserve conditions and the actual quotation on printed p. 222."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Recheck219222Test(unittest.TestCase):
    def test_p222_quote_and_neighbouring_verses(self):
        corpus,_ = reviewed_corpus()
        pages = {p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        p = pages["madarij-v1-p222-draft"]
        self.assertIn("{إِنَّمَا أَنْتَ مُنْذِرُ مَنْ يَخْشَاهَا} [النازعات: 45]",p["ar"])
        self.assertNotIn("{(44) إِنَّمَا",p["ar"])
        self.assertIn("«Ты лишь предостерегаешь того, кто боится Часа»",p["ru"])
        self.assertIn("«Напоминай Кораном тому, кто боится Моей угрозы»",p["ru"])
        self.assertIn("сверена с печатным изданием и восстановлена",pages["madarij-v1-p222-draft-editor-note-01"]["ru"])
        self.assertIn("много в нём этой скверны или мало",pages["madarij-v1-p219-draft"]["ru"])
        self.assertIn("если из-за этого путь прервётся",pages["madarij-v1-p220-draft"]["ru"])
