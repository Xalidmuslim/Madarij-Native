import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages616618ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p616_617_preserve_ten_types_and_attribution(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (616,617)]
        self.assertIn('В одном предании говорится: «Кто постыдился Аллаха',a)
        self.assertIn('Стыдливость подразделяют на десять видов: стыд за проступок',a)
        self.assertTrue(b.startswith('стыдливость от любви; стыдливость служения'))
        self.assertIn('От Меня убегаешь, Адам?',b)

    def test_p618_keeps_examples_and_source_status(self):
        p=self.pages['madarij-v2-p618-draft']
        self.assertIn('В одном предании из исраилият Муса говорит',p)
        self.assertIn('дочь Посланника была его женой',p)
        self.assertNotIn('предшествующих семяизвержению',p)
        self.assertTrue(p.endswith('хотя любящий не знает, в чём'))
