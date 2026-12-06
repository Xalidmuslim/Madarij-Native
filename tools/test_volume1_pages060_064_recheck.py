"""Preserve Ibn al-Qayyim's headings, technical contrast, and parallel wording."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class InspirationAndUnderstandingTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [
            (61,'Четвёртая степень — степень мухаддаса.'),
            (63,'сторонник учения о слиянии, сторонник учения о вселении'),
            (64,'и понимает в тексте то, чего другой не понимает'),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
