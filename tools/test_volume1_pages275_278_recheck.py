import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages275278(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_exact_quote_boundaries(self):
        p = self.row(277)
        self.assertIn('{وَاعْتَصِمُوا بِاللَّهِ هُوَ مَوْلَاكُمْ فَنِعْمَ الْمَوْلَى وَنِعْمَ النَّصِيرُ} [الحج: 78]', p['ar'])
        self.assertIn('«И крепко держитесь за Аллаха: Он — ваш Покровитель.', p['ru'])
        self.assertIn('тот уже наставлен на прямой путь» [Аль ‘Имран, 3:101]', p['ru'])

    def test_preserves_restriction_distinct_actions_and_agency(self):
        self.assertIn('лишь после того, как оставил тебя без помощи и предоставил самому себе', self.row(277)['ru'])
        self.assertIn('что ты крепко держишься за Аллаха, а Он оберегает тебя', self.row(278)['ru'])
        self.assertIn('заподозрит неладное со своей верой и оплакивает смерть своего сердца', self.row(278)['ru'])

    def test_author_wording_preserved_across_page_break(self):
        self.assertIn('более семидесяти раз в день', self.row(275)['ru'])
        self.assertIn('И тебя…', self.row(275)['ru'])
        self.assertTrue(self.row(276)['ru'].startswith('…о Посланник Аллаха?'))
