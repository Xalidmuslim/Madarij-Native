import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages598600ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_positions_and_conditions_are_not_attributed_to_the_wrong_side(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (598,599)]
        self.assertIn('поскольку благодарность, по их мнению, содержит некое притязание',a)
        self.assertIn('если под ним имеют в виду, что раб приписывает действие себе',a)
        self.assertIn('Его содействие, позволение, волю и благодеяние',b)
        self.assertIn('Какое же здесь притязание и какой изъян?',b)
        self.assertTrue(b.endswith('личную выгоду, противную'))

    def test_p600_distinguishes_two_claims_and_avoids_false_attribution(self):
        p=self.pages['madarij-v2-p600-draft']
        self.assertTrue(p.startswith('религиозной воле Господа Всевышнего'))
        self.assertIn('Обязанность благодарить благодетеля не устанавливается разумом',p)
        self.assertIn('разум считает такую благодарность предосудительной',p)
        self.assertIn('На основании подобной аналогии стали поклоняться',p)
        self.assertNotIn('привело их к поклонению',p)
