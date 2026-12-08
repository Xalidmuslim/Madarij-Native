import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages299302(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed,_=reviewed_corpus()
        cls.pages={p['id']:p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self,p):
        return self.pages[f'madarij-v1-p{p}-draft']['ru']

    def test_removes_gloss_and_preserves_rhetorical_agency(self):
        self.assertIn('В делах ослушания он джабрит, а в делах повиновения — кадарит.',self.row(299))
        self.assertIn('тот не пал ниц перед тобой, когда ты ещё находился в чреслах своего отца Адама',self.row(300))
        self.assertIn('“Падите ниц перед Адамом”',self.row(300))

    def test_keeps_parallel_contrasts_and_cross_page_end(self):
        self.assertIn('Как же не быть изгнанным',self.row(301))
        self.assertIn('Как не быть отдалённым',self.row(301))
        self.assertIn('тому, кто его не милует, на Того, Кто его милует',self.row(301))
        self.assertTrue(self.row(302).startswith('…а испытание'))
