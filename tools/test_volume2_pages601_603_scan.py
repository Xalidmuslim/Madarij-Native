import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages601603ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p601_gratitude_benefits_the_servant(self):
        p=self.pages['madarij-v2-p601-draft']
        self.assertIn('Раб и есть тот, кому приносит пользу его благодарность',p)
        self.assertIn('«А кто благодарит, тот благодарит лишь для себя» (ан-Намль, 27:40)',p)
        self.assertNotIn('не становится многочисленнее',p)

    def test_p602_603_parts_of_gratitude_are_not_its_whole(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (602,603)]
        self.assertIn('это означает лишать Благодетеля того, что Ему причитается',a)
        self.assertIn('сделали созерцание целью',a)
        self.assertIn('Эта часть благодарности общая.',b)
        self.assertIn('Её плодом может быть',b)
