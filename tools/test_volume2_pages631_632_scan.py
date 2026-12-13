import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages631632ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p631_examples_and_four_groundings_are_not_lost(self):
        p=self.pages['madarij-v2-p631-draft']
        self.assertIn('с помощью Аллаха, ради Него, по Его велению и в стремлении к Его довольству',p)
        self.assertIn('уберечь их от выхода, который не был бы правдивым',p)
        self.assertTrue(p.endswith('И Мы даровали им язык правды'))

    def test_p632_keeps_all_three_explanations_and_the_transfer_in_19_50(self):
        p=self.pages['madarij-v2-p632-draft']
        self.assertTrue(p.startswith('…возвышенный» (19:50)'))
        self.assertIn('Все три входят в понятие достоинства правдивости',p)
        self.assertIn('нет к этому ни пути, ни доступа',p)
        self.assertEqual(p.count('(30:22)'),1)
