import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Volume2Pages590592ScanTest(unittest.TestCase):
    def test_speakers_and_dar_versus_daritel(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        a,b,c,d=(pages[f'madarij-v2-p{i}-draft'] for i in range(590,594))
        self.assertIn('а первое у них считается более сильным',a)
        self.assertIn('благодарность человека зависит от того, насколько человек',b.replace('насколько он','насколько человек'))
        self.assertIn('Как же мне быть в силах отблагодарить Тебя?',b)
        self.assertIn('Он знал, что это от Меня',b)
        self.assertIn('От общения с тобой',c)
        self.assertTrue(c.endswith('след Своей милости'))
        self.assertTrue(d.startswith('на Своём рабе'))
