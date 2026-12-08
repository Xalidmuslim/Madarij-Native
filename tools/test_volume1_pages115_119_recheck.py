"""Preserve Ibn al-Qayyim's parallel reasoning without rewriting quotations."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class LoveHumilityAndHelpTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (116,"но не покоряешься ему, ты ему не поклоняешься."),
            (116,"но не любишь его, ты ему тоже не поклоняешься."),
            (118,"помочь ему удовлетворить эти страсти."),
            (118,"просить о поддержке, которую Он дарует тебе."),
            (119,"Аллах любит, чтобы Его благодарили."),
            (119,"всё, что есть в Огне, зависит от Него и существует по Его воле."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("к Тебе обращаемся, и к Тебе — возвращение» [аль-Мумтахана, 60:4].",pages['madarij-v1-p117-draft'])
