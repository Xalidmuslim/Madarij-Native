import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages607609ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p607_keeps_limits_and_the_speakers(self):
        p=self.pages['madarij-v2-p607-draft']
        self.assertIn('человек, не охваченный любовью',p)
        self.assertIn('то нет ни дарителя, ни дара',p)
        self.assertIn('Один из них сказал об этом',p)

    def test_p608_p609_keep_service_distinct_from_contemplation(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (608,609)]
        self.assertIn('исполняет Его волю и установления',a)
        self.assertIn('царь взглянул на снег и опустил голову',a.lower())
        self.assertTrue(b.startswith('ради исполнения моей воли».'))
        self.assertIn('сообщите мне об их положении',b)
        self.assertIn('отправится в путь и поспешит',b)
        self.assertTrue(b.endswith('Кто из них обладает'))
