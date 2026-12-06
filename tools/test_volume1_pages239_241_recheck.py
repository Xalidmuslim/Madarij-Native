import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages239241(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_sentence_across_previous_page(self):
        combined = self.row(238)['ru'] + ' ' + self.row(239)['ru']
        self.assertIn('и даже не видит ничего иного, то такое состояние', combined)
        self.assertIn('хотя признаёт это различие', combined)
        self.assertNotIn('Совершенный раб, напротив', self.row(239)['ru'])

    def test_two_separate_excuses(self):
        ru = self.row(240)['ru']
        self.assertIn('кому насильно влили опьяняющий напиток, или тому, кто не знал', ru)

    def test_quran_partial_quantifier_and_preserved_bounds(self):
        p = self.row(241)
        self.assertIn('Он действительно увидел некоторые из величайших знамений своего Господа» [ан-Наджм: 17–18]', p['ru'])
        self.assertIn('لَقَدْ رَأَى مِنْ آيَاتِ رَبِّهِ الْكُبْرَى}', p['ar'])
        self.assertIn('«Видение, которое Мы показали тебе, Мы сделали лишь испытанием для людей»', p['ru'])
        self.assertIn('видел своими глазами в ночь, когда его перенесли.', p['ru'])
        self.assertNotIn('Байт', p['ru'])

    def test_last_parallel_structure(self):
        self.assertIn('В этом его испытание, и испытание им тяжко!', self.row(241)['ru'])
