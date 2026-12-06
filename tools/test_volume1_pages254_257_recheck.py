import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages254257(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_exact_limits_of_al_mumtahanah(self):
        p = self.row(256)
        self.assertIn('بِاللَّهِ وَحْدَهُ} [الممتحنة: 4]', p['ar'])
        self.assertNotIn('{(3) قَدْ كَانَتْ', p['ar'])
        self.assertIn('в одного Аллаха”» [аль-Мумтахана: 4]', p['ru'])

    def test_retains_verse_from_poet_and_contrasts(self):
        self.assertIn('Сиди: ты ведь тот, кого кормят и одевают.', self.row(254)['ru'])
        self.assertIn('чего Возлюбленный желает от него, вытесняет то, чего он сам желает от Возлюбленного', self.row(255)['ru'])
        self.assertIn('хотя сами желания, знания и сообщения различны', self.row(255)['ru'])

    def test_scope_and_two_parts_of_exclusive_worship(self):
        ru = self.row(257)['ru']
        self.assertIn('Отстранение — отрицание, поклонение Ему одному — утверждение', ru)
        self.assertIn('то предел здесь — фана', ru)
