import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages440To443(unittest.TestCase):
    def test_voice_scope_and_kind_of_regret(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("кто кается вскоре после греха", rows["madarij-v1-p441-draft"])
        self.assertIn("Второе мнение, и оно верное", rows["madarij-v1-p442-draft"])
        self.assertIn("от сожаления о том, что не совершил", rows["madarij-v1-p443-draft"])
        self.assertIn("о грехе, который уже совершил", rows["madarij-v1-p443-draft"])
