import unittest

from build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages477478(unittest.TestCase):
    def test_exact_printed_hadith_boundaries_and_transitions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p477 = pages["madarij-v2-p477-draft"]
        p478 = pages["madarij-v2-p478-draft"]
        self.assertIn("И он сказал: «Кто, услышав призыв к молитве, скажет: „Я доволен Аллахом как Господом, исламом как религией и Мухаммадом как Посланником“, тому простятся его грехи».", p477)
        self.assertNotIn("исламского руководства", p477)
        self.assertIn("В этих двух хадисах заключены", p478)
        self.assertIn("больше прав на человека", p478)
        self.assertTrue(p478.endswith("прибегнуть к пище"))
