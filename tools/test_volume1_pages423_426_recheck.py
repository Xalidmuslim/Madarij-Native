import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages423To426(unittest.TestCase):
    def test_modal_scope_and_author_position(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("Аллах знает как грех, а сам раб не знает, что это грех", text["madarij-v1-p423-draft"])
        self.assertIn("на основании довода, который даёт такую уверенность", text["madarij-v1-p424-draft"])
        self.assertIn("покаяние может быть частичным", text["madarij-v1-p425-draft"])
        self.assertIn("относится к иному виду, то покаяние действительно", text["madarij-v1-p426-draft"])
