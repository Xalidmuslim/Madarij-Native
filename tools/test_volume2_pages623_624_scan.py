import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages623624ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p623_keeps_closeness_to_the_obedient_and_quote_boundary(self):
        p=self.pages['madarij-v2-p623-draft']
        self.assertIn('Так Он близок к тем, кто повинуется Ему.',p)
        self.assertIn('Вы не взываете ни к глухому, ни к отсутствующему.',p)
        self.assertTrue(p.endswith('Он ближе к…”»'))
        self.assertEqual(p.count('(2:186)'),1)

    def test_p624_restores_illustration_and_two_temporal_positions(self):
        p=self.pages['madarij-v2-p624-draft']
        self.assertTrue(p.startswith('«…каждому из вас, чем шея его верхового животного»'))
        self.assertIn('где и верховые животные выбиваются из сил',p)
        self.assertIn('приблизиться к ней не получается',p)
        self.assertIn('близостью до неё и близостью после неё',p)
        self.assertTrue(p.endswith('между двумя познаниями:'))
