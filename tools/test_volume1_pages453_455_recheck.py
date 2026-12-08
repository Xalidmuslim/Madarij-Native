import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages453To455(unittest.TestCase):
    def test_analogies_and_different_outcomes(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("место для полуденного отдыха", rows["madarij-v1-p453-draft"])
        self.assertIn("не став ни лучше, ни хуже", rows["madarij-v1-p454-draft"])
        self.assertIn("дальше, чем успел бы без остановки", rows["madarij-v1-p455-draft"])
        self.assertIn("достоинство коллективной молитвы и её совершения в начале времени", rows["madarij-v1-p455-draft"])
