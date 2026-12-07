import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages444To447(unittest.TestCase):
    def test_opinion_and_author_voice(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("за одно и то же действие человек с одной стороны", rows["madarij-v1-p444-draft"])
        self.assertIn("Верно следующее", rows["madarij-v1-p445-draft"])
        self.assertIn("действительно установлены и запрет, и повеление", rows["madarij-v1-p446-draft"])
        self.assertIn("Верно то, что покаяние здесь возможно", rows["madarij-v1-p447-draft"])
