import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages262266(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_comparison_at_page_boundary(self):
        combined = self.row(261)['ru']+' '+self.row(262)['ru']
        self.assertIn('каких больше и какие весомее по степени и качеству', combined)

    def test_distinguishes_two_establishments_and_keeps_parallel(self):
        ru = self.row(264)['ru']
        self.assertIn('вселенское решение становится доводом Аллаха против раба', ru)
        self.assertIn('повеление становится доводом Аллаха против раба', ru)
        self.assertTrue(ru.endswith('покоряется Ему,'))
        self.assertTrue(self.row(265)['ru'].startswith('сокрушается'))

    def test_quotation_is_uninterrupted_at_range_end(self):
        self.assertTrue(self.row(266)['ru'].endswith('а…'))
        self.assertTrue(self.row(267)['ru'].startswith('…третий:'))
