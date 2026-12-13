import unittest

from tools.build_reviewed_bilingual_volume2 import quoted_text, reviewed_corpus


class Volume2Pages465466Test(unittest.TestCase):
    def setUp(self):
        corpus, _ = reviewed_corpus()
        self.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def test_exact_quote_crosses_the_printed_boundary(self):
        p465 = self.pages["madarij-v2-p465-draft"]
        p466 = self.pages["madarij-v2-p466-draft"]
        start = p465.split("\n\n")[-1]
        end = p466.split("\n\n")[0]
        self.assertTrue(start.endswith("Первая степень — терпение в воздержании от греха,"))
        self.assertEqual(p466.count("«"), 0)
        self.assertTrue(end.startswith("когда человек помнит о предостережении"))
        self.assertEqual(quoted_text(start + " " + end), [
            "«Терпение имеет три степени. Первая степень — терпение в воздержании от греха, "
            "когда человек помнит о предостережении, чтобы сохранить веру и остерегаться запретного. "
            "Но ещё лучше воздерживаться от греха из стыда»",
        ])

    def test_preserves_the_three_relations_and_ends_with_the_reference(self):
        p465 = self.pages["madarij-v2-p465-draft"]
        opening = p465.split("\n\n")[0]
        self.assertIn("терпит ради Аллаха, терпит с помощью Аллаха и терпит вместе с Аллахом", opening)
        p466 = self.pages["madarij-v2-p466-draft"]
        self.assertIn("созерцание смыслов имён и атрибутов", p466)
        self.assertTrue(p466.endswith("как те, кто подобен Сухайбу."))
        self.assertNotIn("Умар", p466)
