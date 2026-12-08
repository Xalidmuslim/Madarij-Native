import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages242245(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_four_fine_distinctions(self):
        ru = self.row(242)['ru']
        self.assertIn('различия между творением и повелением', ru)
        self.assertIn('различия религиозной воли внутри всеохватной вселенской воли', ru)
        self.assertIn('среди всего, что Он предопределил и решил', ru)

    def test_two_parts_of_the_proof(self):
        self.assertIn('Здесь сходятся пути людей, и отсюда берёт начало их расхождение.', self.row(243)['ru'])
        self.assertIn('обязательны и повеление, и запрет', self.row(244)['ru'])

    def test_quotation_crossing_page_boundary_is_intact(self):
        a,b=self.row(244),self.row(245)
        self.assertTrue(a['ru'].endswith('Они скажут: “Аллаху”.'))
        self.assertTrue(b['ru'].startswith('Скажи: “Неужели вы не устрашитесь?”'))
        self.assertIn('[аль-Муминун: 84–89]', b['ru'])

    def test_no_interpolated_attribution_in_author_text(self):
        ru = self.row(245)['ru']
        self.assertNotIn('по оценке автора', ru)
        self.assertIn('порвал с религией Аллаха и со всеми Его посланниками и Писаниями', ru)
        self.assertTrue(ru.endswith('ведь ему приходится различать'))
