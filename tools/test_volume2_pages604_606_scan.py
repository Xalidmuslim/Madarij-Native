import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages604606ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_two_groups_are_distinguished_in_quoted_definition(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (604,605)]
        self.assertIn('Для того, кому разные состояния равны, она выражает довольство',a)
        self.assertIn('А у того, кто различает состояния',a)
        self.assertTrue(a.endswith('встречает беды, которые'))
        self.assertTrue(b.startswith('большинство встречает потерей самообладания'))
        self.assertIn('первым среди них будет призван',b)

    def test_third_degree_preserves_three_modes_and_limits(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (605,606)]
        self.assertIn('не видит от Него ни милости, ни тяготы',a)
        self.assertTrue(a.endswith('забывают о своём почёте'))
        self.assertTrue(b.startswith('и о близости'))
        self.assertIn('ему становится легче переносить тяготы, если он ещё не способен находить в них сладость',b)
