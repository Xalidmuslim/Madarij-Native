"""Check that labels, conditions and rights are not conflated."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages496To499Test(unittest.TestCase):
    def test_author_reasoning(self):
        data, _ = reviewed_corpus()
        rows = {p["id"]: p for c in data["chapters"] for p in c["paragraphs"]}
        def ru(page):
            return rows[f"madarij-v1-p{page}-draft"]["ru"]
        self.assertIn("причитающееся им должно быть возвращено сполна", ru(496))
        self.assertIn("малы лишь в сравнении с нововведениями", ru(497))
        self.assertIn("среди намеренно совершённых грехов есть и большие, и малые", ru(498))
        self.assertIn("ложное обвинение в прелюбодеянии и само прелюбодеяние", ru(499))
