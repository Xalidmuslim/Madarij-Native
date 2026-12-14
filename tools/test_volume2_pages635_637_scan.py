import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages635637ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p635_distinguishes_what_reaches_the_truthful_and_adversary(self):
        p=self.pages['madarij-v2-p635-draft']
        self.assertIn('от Истинного к нему не приходит то, что приходит к правдивому',p)
        self.assertIn('шайтан не противится ему так, как противится правдивому',p)
        self.assertIn('сообразно широте и величию того, чего он ищет',p)

    def test_p636_637_keep_the_cross_page_subject_and_burden_image(self):
        p=self.pages['madarij-v2-p636-draft']
        q=self.pages['madarij-v2-p637-draft']
        self.assertIn('куда бы ни направлялись их верблюды',p)
        self.assertTrue(p.endswith('даже ради чего-то лучшего…'))
        self.assertTrue(q.startswith('…он сам считает'))
        self.assertIn('Так поступает лжец',q)
        self.assertIn('Он не меняет положения под такой ношей',q)
