"""Regression for source-confirmed wording on pp. 542–545."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages542To545Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = [
            (542, 'Если хочешь узнать их, возьми описание их признаков из слов Господа миров'),
            (542, 'хотя в его сердце ложь и неправда.'),
            (542, 'в чём для них благо в земной и Последней жизни.'),
            (542, 'из скупости не хотят на пути Аллаха и ради Его довольства'),
            (543, 'расходовать своё имущество. Сколько раз'),
            (543, 'понял бы, как далеки они от верного пути и как упорно отворачиваются от откровения.'),
            (544, 'в Своей Книге Своей священной Сущностью, принеся великую клятву. Люди, обладающие прозрением, понимают её смысл,'),
            (544, 'Так те, кто вызывает подозрения, лгут и клянутся, чтобы слушатель счёл их правдивыми.'),
            (545, 'Они совершают её торопливо, словно ворон клюёт, ведь это молитва тел, а не сердец.'),
            (545, 'Так они поступают с творениями, а описанное выше характеризует их отношение к Творцу.'),
        ]
        for page, sentence in expected:
            with self.subTest(page=page, sentence=sentence):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])
