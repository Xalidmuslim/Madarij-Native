"""Protect the semantic and stylistic recheck of the full section on p. 390."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneStylePage390(unittest.TestCase):
    def test_exact_images_and_term_contrast(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        page = pages["madarij-v1-p390-draft"]
        for phrase in (
            "приобретает более достойное ценой менее достойного",
            "исполнением повеления укрепляет собранность сердца, а собранностью сердца укрепляет себя для исполнения повеления",
            "Сколько ног оступилось здесь и сколько умов заблудилось!",
            "вышел из города собственного естества",
            "где сходятся пути и где они расходятся",
        ):
            self.assertIn(phrase, page["ru"])
        self.assertIn("اشترى الفاضلَ بالمفضول", page["ar"])
        self.assertNotIn("различение, основанное на повелении", page["ru"])
