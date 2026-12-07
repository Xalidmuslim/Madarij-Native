"""Protect distinctions and references restored on printed pp. 531–534."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages531To534StyleTest(unittest.TestCase):
    def test_terms_and_referents_remain_clear(self):
        corpus, _ = reviewed_corpus()
        p = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("суть суджуда", p["madarij-v1-p531-draft"])
        self.assertIn("Такой обет тяжелее клятвы", p["madarij-v1-p532-draft"])
        self.assertIn("В этом корень многобожия в мире", p["madarij-v1-p533-draft"])
        self.assertIn("когда мы посещаем их могилы", p["madarij-v1-p533-draft"])
        self.assertIn("всё остальное будет легче этих двух недугов", p["madarij-v1-p534-draft"])
