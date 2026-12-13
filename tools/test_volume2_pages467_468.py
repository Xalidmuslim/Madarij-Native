import unittest

from tools.build_reviewed_bilingual_volume2 import quoted_text, reviewed_corpus


class Volume2Pages467468Test(unittest.TestCase):
    def setUp(self):
        corpus, _ = reviewed_corpus()
        self.pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}

    def test_caution_is_not_assertion_of_actual_harm(self):
        p467 = self.pages["madarij-v2-p467-draft"]
        self.assertIn("от многого из дозволенного из опасения, что оно приведёт человека к запретному", p467)
        self.assertIn("Аллах наблюдает за ним, и его сердце обращено к Нему", p467)
        self.assertNotIn("если она действительно приводит", p467)

    def test_one_hadith_quote_and_preserved_definition(self):
        p467 = self.pages["madarij-v2-p467-draft"]
        hadith, = quoted_text(p467)
        self.assertEqual(hadith.count("не является верующим"), 4)
        self.assertIn("на кого люди в этот миг поднимают взоры", hadith)
        self.assertTrue(hadith.endswith("Остерегайтесь, остерегайтесь! И после этого покаяние остаётся открытым»"))
        p468 = self.pages["madarij-v2-p468-draft"]
        self.assertIn("«Вторая степень — терпение в повиновении: постоянно соблюдать его, оберегать искренность в нём и улучшать его посредством знания»", quoted_text(p468))
        self.assertIn("здоровье и то, от чего зависит жизнь", p468)
