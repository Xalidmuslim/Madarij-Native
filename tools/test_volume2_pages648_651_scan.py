import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages648651ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p648_649_keep_the_alternatives_and_criterion(self):
        for p in (648,649):
            self.assertIn('или его состоянию, или его времени', self.pages[f'madarij-v2-p{p}-draft'])
        self.assertIn('по его отсутствию узнают, что её нет',self.pages['madarij-v2-p649-draft'])

    def test_p650_651_keep_borrowing_and_distinguish_the_opinions(self):
        self.assertIn('одежду, данную взаймы', self.pages['madarij-v2-p650-draft'])
        p=self.pages['madarij-v2-p651-draft']
        self.assertLess(p.index('по этому взгляду, действует только Аллах'),p.index('раб действительно действует'))
        self.assertIn('Того, Кто приводит её в действие',p)
