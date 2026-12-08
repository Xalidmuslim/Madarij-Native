import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOneAuthorStylePages464To467(unittest.TestCase):
    def test_source_meaning_and_quote_limits(self):
        doc, _ = reviewed_corpus()
        p = {e["id"]: e for c in doc["chapters"] for e in c["paragraphs"]}
        def ru(page):
            return p[f"madarij-v1-p{page}-draft"]["ru"]
        self.assertIn("человек пьёт лекарство, чтобы избавиться от трудноизлечимой болезни", ru(464))
        self.assertIn("дождём из облаков твоих век", ru(465))
        self.assertIn("заполнить почти всю землю", ru(466))
        self.assertIn("прощением примерно такой же меры", ru(466))
        self.assertIn("Кто знает, что Я властен прощать", ru(467))
        self.assertIn("О Мои рабы, которые преступили меру", ru(467))
        self.assertNotIn("Скажи: О Мои рабы", ru(467))
        self.assertIn("Именно в этом суть покаяния", ru(467))
