"""Preserve Ibn al-Qayyim's parallel terms and stages of argument."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Argument133135Test(unittest.TestCase):
    def test_parallel_terms_and_repeated_support(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p133, p134, p135 = (pages[f"madarij-v1-p{n}-draft"] for n in (133, 134, 135))
        for text, expected in (
            (p133, "Кто предпочитает долю своего духа праву своего Господа"),
            (p134, "В доказательство они говорят: дело поклоняющегося не приносит пользы никому, кроме него самого, а дело того, кто помогает людям, приносит пользу и другим. Разве можно их сравнить?"),
            (p134, "По их словам, именно поэтому превосходство учёного над поклоняющимся"),
            (p135, "В доказательство они также говорят: когда поклоняющийся умирает, его дело прекращается. Дело же того, кто приносит пользу другим, не прекращается, пока сохраняется польза, причиной которой он стал."),
            (p135, "В доказательство они также говорят: пророки, мир им,"),
            (p135, "в каждое время делать то, чем доволен Всевышний Господь"),
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, text)
