import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages448To452(unittest.TestCase):
    def test_distinct_rights_and_voice(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("либо, сообщив о нарушении, получить его прощение", rows["madarij-v1-p448-draft"])
        self.assertIn("два прямо высказанных им мнения", rows["madarij-v1-p449-draft"])
        self.assertIn("просит Аллаха простить того человека", rows["madarij-v1-p450-draft"])
        self.assertIn("Из двух мнений верно это, как ты уже увидел", rows["madarij-v1-p451-draft"])
