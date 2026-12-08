"""Preserve Ibn al-Qayyim's distinctions on hearing and inspiration."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class HearingAndInspirationTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [[69,"Эта степень слышания достигается только через слух, тогда как понимание шире её"],[70,"Я говорю: тахдис — более узкое понятие, чем ильхам."],[71,"то есть в состоянии близости и присутствия."]]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
