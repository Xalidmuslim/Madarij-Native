import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages335338(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n):
        return self.rows[f'madarij-v1-p{n}-draft']

    def test_335_mother_quote_and_repeated_exaltation(self):
        self.assertIn('Аллах милосерднее к Своим рабам, чем мать к своему ребёнку',self.row(335))
        self.assertIn('будто Он оставил человека без цели. От этого Он также объявил Себя пречистым.',self.row(336))

    def test_cross_page_337_to_338(self):
        self.assertTrue(self.row(337).endswith('то, что…'))
        self.assertTrue(self.row(338).startswith('…Он любит. В этом и состоит суть радости.'))
