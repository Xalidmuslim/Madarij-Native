import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages641643ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p641_keeps_two_distinct_harms_and_authors_reply(self):
        p=self.pages['madarij-v2-p641-draft']
        self.assertIn('Однако это утверждение требует уточнения',p)
        self.assertIn('люди перестанут брать с него пример и следовать за ним в добрых делах',p)
        self.assertIn('а невежественные начнут подражать его дурным поступкам',p)
        self.assertIn('может быть одним из её признаков',p)

    def test_p642_643_keep_the_quoted_definition_and_its_explanation(self):
        p=self.pages['madarij-v2-p642-draft']
        q=self.pages['madarij-v2-p643-draft']
        self.assertIn('действительности самой вещи, её осуществления и существования',p)
        self.assertIn('в ней ничего не убавилось',p)
        self.assertIn('в котором нет примеси показухи, вялости или раздвоения',q)
        self.assertIn('прежние упущенные возможности восполняет, насколько может',q)
