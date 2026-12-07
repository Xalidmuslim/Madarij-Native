import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages431To434(unittest.TestCase):
    def test_quote_and_argument_boundaries(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        a = rows["madarij-v1-p432-draft"]
        self.assertIn("صَدَقَاتِكُمْ بِالْمَنِّ وَالْأَذَى} [البقرة: 264]", a["ar"])
        self.assertNotIn("(263)", a["ar"])
        self.assertIn("попрёками и причинением обиды»", a["ru"])
        self.assertIn("границей печатной цитаты", rows["madarij-v1-p432-draft-editor-note-02"]["ru"])
        self.assertIn("лишь равную ей по весу часть", rows["madarij-v1-p434-draft"]["ru"])
