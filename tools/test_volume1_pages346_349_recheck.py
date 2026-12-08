import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages346349(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n):
        return self.rows[f'madarij-v1-p{n}-draft']

    def test_images_and_subjects_remain_clear(self):
        self.assertIn('чей чуб в Его руке',self.row(346))
        self.assertIn('распознавать замыслы врага',self.row(347))
        self.assertIn('и сохранит свет веры, шайтан станет подстерегать его',self.row(348))
        self.assertIn('Шайтан предпочитает одолеть его',self.row(349))
        self.assertIn('«При единобожии грех не вредит',self.row(349))
