import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages303306(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed,_=reviewed_corpus()
        cls.pages={p['id']:p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self,p,suffix=''):
        return self.pages[f'madarij-v1-p{p}-draft{suffix}']

    def test_whole_verse_and_exact_start_end(self):
        p=self.row(305)
        self.assertIn('{وَقُلِ الْحَمْدُ لِلَّهِ الَّذِي',p['ar'])
        self.assertIn('وَكَبِّرْهُ تَكْبِيرًا} [الإسراء: 111]',p['ar'])
        self.assertNotIn('تَكْبِيرًا (111) الْحَمْدُ',p['ar'])
        self.assertIn('«И скажи: “Хвала Аллаху, Который',p['ru'])

    def test_preserves_context_and_quotation_after_it(self):
        self.assertIn('Один из признаков подлинности таубы — искать оправдания для других',self.row(305)['ru'])
        self.assertIn('в полной мере соблюдает право своего Господа',self.row(306)['ru'])
        self.assertIn('Я служил Посланнику Аллаха десять лет.',self.row(306)['ru'])
