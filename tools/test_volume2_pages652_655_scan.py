import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages652655ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p652_653_keeps_action_attribution_and_order_of_quotes(self):
        p=self.pages['madarij-v2-p652-draft']
        q=self.pages['madarij-v2-p653-draft']
        self.assertIn('а для приближённого — грех',p)
        self.assertLess(q.index('«Тебя одного просим о помощи»'),q.index('«Тебе одному поклоняемся»'))

    def test_p654_655_keeps_response_separate_and_restores_criterion(self):
        self.assertTrue(self.pages['madarij-v2-p654-draft'].rstrip().endswith('внутренний опыт».'))
        q=self.pages['madarij-v2-p655-draft']
        self.assertTrue(q.startswith('Ответ таков:'))
        self.assertIn('подобна тому, как разорившийся в знании переводит долг',q)
        self.assertIn('проверяют им, как на пробном камне',q)
