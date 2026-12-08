"""Distinguish the competing senses of lamam without silently preferring one."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages484To487Test(unittest.TestCase):
    def test_wording_preserves_competing_positions(self):
        data, _ = reviewed_corpus()
        ps = {p["id"]: p for c in data["chapters"] for p in c["paragraphs"]}
        def ru(page):
            return ps[f"madarij-v1-p{page}-draft"]["ru"]
        self.assertIn("мерзостей, кроме ламам» [ан-Наджм: 32]", ru(484))
        self.assertIn("относится к большим грехам", ru(485))
        self.assertIn("исключаемое не входит в число больших грехов", ru(485))
        self.assertIn("Большинство считает «ламам» тем, что ниже больших грехов", ru(486))
        self.assertIn("мусульманин совершает не один раз, а затем кается", ru(487))
