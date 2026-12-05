"""Regression for source-confirmed wording on pp. 391–402."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages391To402Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = [
            (391, "Отсюда же следовали и другие ложные выводы"),
            (392, "У всякого, кто упражняется в духовной практике и очищает себя изнутри"),
            (395, "естественное понимание, которое они выражают словами"),
            (397, "противоречит и доводам разума, и переданным текстам"),
            (398, "нет ни предписания поступать так, ни разрешения"),
            (399, "Не упрекай меня за подробность: в этом вопросе многие оступаются"),
            (401, "легче нести тяготы этого дела"),
            (401, "с трудом переходишь к следующей суре или к следующему аяту"),
        ]
        for page, sentence in expected:
            with self.subTest(page=page, sentence=sentence):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
        for page in [391, 393, 400]:
            self.assertIn(f"madarij-v1-p{page}-draft-editor-note-01", text)
