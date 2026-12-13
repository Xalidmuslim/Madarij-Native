import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages621622ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p621_no_opposition_and_gaze_is_not_reversed(self):
        p=self.pages['madarij-v2-p621-draft']
        self.assertIn('Эти слова не противоречат друг другу',p)
        self.assertIn('это сердце раба перестаёт замечать',p)
        self.assertIn('тяготы послушания',p)
        self.assertIn('любящий острее чувствует его безобразие',p)

    def test_p622_distinguishes_target_of_complaint_and_support(self):
        p=self.pages['madarij-v2-p622-draft']
        self.assertIn('жаловаться кому-либо, кроме Аллаха',p)
        self.assertIn('покровительство, помощь и защиту',p)
        self.assertIn('ни соединения, ни смешения, ни соседства, ни нахождения в стороне',p)
        self.assertEqual(p.count('(58:7)'),1)
        self.assertEqual(p.count('(29:69)'),1)
