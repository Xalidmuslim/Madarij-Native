import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages407To410(unittest.TestCase):
    def test_causality_distinctions_and_metaphor(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("а в его глазах этих дел стало много", rows["madarij-v1-p407-draft"])
        self.assertIn("дать ему наставление", rows["madarij-v1-p408-draft"])
        self.assertIn("эти пути сродни друг другу", rows["madarij-v1-p409-draft"])
        self.assertIn("он остановился на этом перевале и призывал творения к этому перевалу", rows["madarij-v1-p410-draft"])
