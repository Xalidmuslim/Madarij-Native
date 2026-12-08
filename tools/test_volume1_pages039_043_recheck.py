"""Check source distinctions and separate author's gloss from fixed quotations."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class DivineSpeechAndPraiseTest(unittest.TestCase):
    def test_contextual_meaning_and_quote_boundary(self):
        c,_ = reviewed_corpus()
        p = {x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n, text in (
            (39,'А с некоторыми из них Он говорил через Своего посланника из числа ангелов; это пророки, мир им.'),
            (40,'Тем самым Он показал, что отсутствие качеств совершенства исключает божественность.'),
            (42,'если Аллах восхваляет Себя в Коране посредством отрицания, то потому, что это отрицание'),
            (43,'«Всё могущество принадлежит Аллаху» [«Фатыр», 35:10]. «Могущественный» — Тот, Кому присуще могущество.'),
        ):
            with self.subTest(page=n):
                self.assertIn(text,p[f'madarij-v1-p{n:03}-draft'])
