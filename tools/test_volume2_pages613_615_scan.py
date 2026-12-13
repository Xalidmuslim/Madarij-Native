import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages613615ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p613_614_keep_reporting_status_and_conditional_quote(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (613,614)]
        self.assertIn('В одном предании приводятся слова Аллаха',a)
        self.assertTrue(a.endswith('Я заставляю'))
        self.assertIn('В противном случае Я взыщу с тебя строгим расчётом',b)
        self.assertIn('Если же сам не внемлешь увещеванию',b)

    def test_p615_distinguishes_human_shame_from_analogy(self):
        b=self.pages['madarij-v2-p615-draft']
        self.assertIn('не испытал бы ни такого, ни близкого к нему стыда',b)
        self.assertIn('Это верно о том, кто увидел проступок.',b)
        self.assertTrue(b.endswith('она иного рода. Её не постигают'))
