"""Regression for source-confirmed Russian wording on pp. 363–370."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages363To370Test(unittest.TestCase):
    def test_russian_recheck(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = {
            363: "не о неповиновении разуму, а о неповиновении предостерегавшим их",
            365: "Так не стал бы говорить даже обычный здравомыслящий человек",
            366: "Порочность этих поступков присуща им самим",
            367: "такой ответ не был бы убедительным",
            368: "предъявление им довода и доведение до них повелений и запретов",
            369: "не входящему в область могущества",
            370: "Аллах может оставить людей без повелений, запретов и воздаяния",
        }
        for page, sentence in expected.items():
            with self.subTest(page=page):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
        self.assertIn("восстановлено последнее слово «غَافِلُونَ»",
                      text["madarij-v1-p363-draft-editor-note-01"])
