import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages633634ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p633_restores_key_and_goal_and_keeps_citation_bounded(self):
        p=self.pages['madarij-v2-p633-draft']
        self.assertIn('а исключительную правдивость — целью правдивости',p)
        self.assertIn('Ложь ведёт к нечестию, и человек продолжает лгать',p)
        self.assertNotIn('нечестие ведёт в Огонь',p)
        self.assertIn('Всё это несовместимо с исключительной правдивостью',p)

    def test_p634_keeps_attribution_and_does_not_invent_a_promise(self):
        p=self.pages['madarij-v2-p634-draft']
        self.assertIn('Хаким ибн Хизам, да будет Аллах доволен им, говорил: Посланник Аллаха сказал',p)
        self.assertIn('это верность Аллаху на деле',p)
        self.assertNotIn('исполнить обещанное',p)
        self.assertIn('остаётся в одном состоянии сорок лет',p)
