"""Regression for source-confirmed wording on pp. 403–410."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages403To410Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = [
            (403, "в которых велено сохранять присутствие сердца и смирение"),
            (404, "Они усердно стремятся к этому воздаянию"),
            (407, "кого дела повиновения привели к высокомерию и заслонили от него изъяны"),
            (408, "Таково Его воздаяние и таков почёт, которым Он удостаивает тех"),
            (409, "Джахмиты отрицают качества и единобожие, а сторонники этого пути — повеление и убудийю"),
            (409, "этот ведёт к отказу от поклонения Ему через растворение"),
            (410, "как джахмиты и мутазилиты обычно клеветали на сторонников Сунны и хадиса"),
        ]
        for page, sentence in expected:
            with self.subTest(page=page, sentence=sentence):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
