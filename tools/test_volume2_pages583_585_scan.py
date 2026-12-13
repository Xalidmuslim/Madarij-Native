import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Volume2Pages583585ScanTest(unittest.TestCase):
    def test_exact_choice_and_critiqued_experience_are_distinct(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        a,b,c,d=(pages[f'madarij-v2-p{i}-draft'] for i in range(583,587))
        self.assertIn('Таков смысл слов шейха.',a)
        self.assertIn('Но здесь есть два вопроса.',a)
        self.assertTrue(a.endswith('Он отрешился'))
        self.assertTrue(b.startswith('от своего природного'))
        self.assertIn('ни условием, ни необходимым следствием',b)
        self.assertTrue(b.endswith('И он видит всё это'))
        self.assertTrue(c.startswith('как чистую милость и щедрость'))
        self.assertIn('(81:28) и созерцанием',c)
        self.assertIn('(81:29). И у Аллаха просят помощи.',c)
        self.assertTrue(d.startswith('**Раздел. Благодарность'))
