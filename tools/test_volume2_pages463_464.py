import unittest

from tools.build_reviewed_bilingual_volume2 import quoted_text, reviewed_corpus


class Volume2Pages463464Test(unittest.TestCase):
    def test_exact_ayub_excerpts_and_attribution(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        page = pages["madarij-v2-p463-draft"]
        self.assertIn("Но это одно из неприемлемых его высказываний.", page)
        self.assertEqual(quoted_text(page)[-2:], [
            "«Поистине, Мы нашли его терпеливым»",
            "«Как прекрасен этот раб! Поистине, он вновь и вновь обращался к Аллаху»",
        ])

    def test_reward_contrast_and_three_motives(self):
        corpus, _ = reviewed_corpus()
        page = next(p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]
                    if p["id"] == "madarij-v2-p464-draft")
        self.assertIn("Награду других Он сделал исчисляемой, а их награду — без счёта.", page)
        self.assertIn("терпение лучше для тех, кто терпит", page)
        reasons = page.split("\n\n")[-1]
        marks = ["стремление к чему-то иному", "другое стремление соперничает",
                 "чего хочет от любимого, а не к тому, чего хочет сам любимый"]
        indices = [reasons.index(mark) for mark in marks]
        self.assertEqual(indices, sorted(indices))
        self.assertEqual(quoted_text(page), [])
