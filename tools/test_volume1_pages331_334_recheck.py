import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages331334(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n):
        return self.rows[f'madarij-v1-p{n}-draft']

    def test_who_grants_honors_and_who_turns_away(self):
        p=self.row(332)
        self.assertIn('Своего раба и любимого Он создал для Себя, приготовил ему различные почести',p)
        self.assertIn('Если же этот раб подвергает себя Его гневу', p)
        self.assertIn('передаёт Ему поводья и вручает Ему узду', self.row(333))
        self.assertIn('Сынок, куда ты уйдёшь от меня?',self.row(334))
