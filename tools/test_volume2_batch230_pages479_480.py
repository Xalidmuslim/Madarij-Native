import unittest

from build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages479480(unittest.TestCase):
    def test_strangeness_and_two_modes_of_contentment(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p479 = pages["madarij-v2-p479-draft"]
        p480 = pages["madarij-v2-p480-draft"]
        self.assertIn("«О Аллах, прибавь мне странничества, отчуждённости от мира и отрады близости к Тебе»", p479)
        self.assertIn("унижение — в почёте", p479)
        self.assertIn("довольство приобретается, если смотреть на его причины, и даётся в дар, если смотреть на само довольство", p480)
        self.assertIn("Кто доволен своим Господом, тем доволен Аллах.", p480)
        self.assertNotIn("**Раздел**", p480)
