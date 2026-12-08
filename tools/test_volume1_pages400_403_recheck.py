import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages400To403(unittest.TestCase):
    def test_semantic_distinctions(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn("спросить с себя за них", rows["madarij-v1-p400-draft"])
        self.assertIn("в его глазах их становится много", rows["madarij-v1-p401-draft"])
        self.assertIn("спастись можно только по прощению и милости Аллаха", rows["madarij-v1-p402-draft"])
        self.assertIn("им кажется, что они не нуждаются", rows["madarij-v1-p402-draft"])
        self.assertIn("поклонение, в котором раб ищет того, чего хочет сам", rows["madarij-v1-p403-draft"])
        self.assertNotIn("поклонение собственному желанию", rows["madarij-v1-p403-draft"])
