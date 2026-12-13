import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages610612ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p610_distinguishes_attribution_and_continues_question(self):
        p=self.pages['madarij-v2-p610-draft']
        self.assertTrue(p.startswith('болезненной любовью, которая исходит от собственной души'))
        self.assertIn('рассказывал, что один из познавших сказал:',p)
        self.assertIn('а не того, чего Аллах хочет от них',p)

    def test_p611_p612_preserve_hadith_variants_and_wordplay(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (611,612)]
        self.assertIn('семьдесят с лишним или шестьдесят с лишним',a)
        self.assertIn('Стыдливость приносит только благо',a)
        self.assertIn('среди слов прежних пророков до людей дошло',b)
        self.assertIn('дождя (الحيا), но оно заканчивается на алиф без хамзы',b)
        self.assertNotIn('хайа',b)
