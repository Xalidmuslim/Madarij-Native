import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages358365(unittest.TestCase):
    def test_reading_and_restored_quotation(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        self.assertIn("во всех этих действиях послушание", get(358)["ru"])
        self.assertIn("здесь нет никакого “другого”!", get(358)["ru"])
        self.assertIn("само действие было бы источником", get(359)["ru"])
        self.assertIn("во вкусах, запахах и в том, что видим", get(362)["ru"])
        self.assertIn("وَأَهْلُهَا غَافِلُونَ} [131]", get(363)["ar"])
        self.assertIn("пока их жители были беспечны» [131]", get(363)["ru"])
