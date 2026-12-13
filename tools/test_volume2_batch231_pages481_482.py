import unittest
from build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages481482(unittest.TestCase):
    def test_scanned_condition_and_argument(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p481, p482 = (pages[f"madarij-v2-p{n}-draft"] for n in (481, 482))
        self.assertIn("если оставишь меня, я буду поклоняться Тебе", p481)
        self.assertNotIn("оставишь в испытании", p481)
        self.assertIn("ни в земной жизни, ни в барзахе, ни в Последней жизни", p481)
        self.assertIn("это всего лишь терпение", p482)
        self.assertIn("нет таких препятствий и таких безводных просторов", p482)
        self.assertIn("**Раздел**", p482)
