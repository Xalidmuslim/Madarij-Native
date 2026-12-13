import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages619620ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p619_distinguishes_the_giver_and_the_recipient(self):
        p=self.pages['madarij-v2-p619-draft']
        self.assertIn('а любимые подчиняют себе их самих',p)
        self.assertIn('страх перед этой властью любви уходит',p)
        self.assertTrue(p.endswith('Доходит до того, что некоторые'))

    def test_p620_keeps_the_causal_direction_and_the_definition(self):
        p=self.pages['madarij-v2-p620-draft']
        self.assertIn('стыдится смущения того, кто принимает дар',p)
        self.assertIn('за то, что она мирится с собственным недостатком',p)
        self.assertIn('она рождается из благоговения, соединённого с любовью',p)
        self.assertIn('дарованные ему блага и свои упущения',p)
