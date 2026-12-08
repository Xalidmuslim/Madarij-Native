"""Preserve Ibn al-Qayyim's contrasts and comparison of a child's trust."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class TrustAndWorshipTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (125,"кто в какой-то мере поклоняется Аллаху, но не просит Его о помощи."),
            (125,"поклонение неполно: его не сопровождает просьба о помощи."),
            (127,"когда он чего-то желает или боится и родители могут ему помочь."),
            (128,"И в явном, и в сокровенном они поступают только ради Лика Аллаха."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("«Кто уповает на Аллаха, тому Он достаточен» [ат-Таляк, 65:3]",pages['madarij-v1-p127-draft'])
