import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages342345(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n):
        return self.rows[f'madarij-v1-p{n}-draft']

    def test_full_40_6_and_author_attribution(self):
        p=self.row(343)
        self.assertIn('{وَكَذَلِكَ حَقَّتْ كَلِمَتُ',p['ar'])
        self.assertIn('أَصْحَابُ النَّارِ} [غافر: 6]',p['ar'])
        self.assertIn('И так сбылось слово твоего Господа',p['ru'])
        self.assertIn('Хусайну ибн аль-Мунзиру',self.row(344)['ru'])

    def test_345_vantage_point_of_observer(self):
        self.assertIn('глядя на свои дурные дела, перестаёт видеть за собой хоть одно благое дело',self.row(345)['ru'])
