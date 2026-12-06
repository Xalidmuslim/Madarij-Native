import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages307310(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_right_and_argument_retained(self):
        self.assertIn('Аллаха и Его право,', self.row(307)['ru'])
        text = self.row(308)['ru']
        self.assertIn('Даже если бы оно было верным, а оно неверно', text)
        self.assertIn('сами они не были бы оправданы', text)
        self.assertIn('искать для них оправдание не входит в суть таубы', text)

    def test_diction_and_ship_metaphor(self):
        self.assertIn('промах шейхуль-ислама', self.row(309)['ru'])
        self.assertIn('ни сдвинуться с места', self.row(309)['ru'])
        self.assertIn('По предопределению они взошли на корабль повеления', self.row(310)['ru'])

    def test_quran_quote_extent_in_edition(self):
        p = self.row(310)
        self.assertIn('وَغِيضَ الْمَاءُ وَقُضِيَ الْأَمْرُ} واستوت', p['ar'])
        self.assertIn('«вода спала, и дело было завершено» [Худ, 11:44]. И корабль пристал', p['ru'])
        self.assertIn('«И было сказано: „Прочь, несправедливый народ!“» [Худ, 11:44]', p['ru'])
        self.assertTrue(p['ar'].endswith('{وَمَا'))
