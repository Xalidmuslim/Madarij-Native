import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages629630ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p629_retains_three_domains_and_editorial_source_distinction(self):
        p=self.pages['madarij-v2-p629-draft']
        self.assertIn('Правдивость присутствует во всех этих трёх вещах.',p)
        self.assertIn('стал называться «ас-Сиддик» без всяких уточнений',p)
        self.assertIn('среди людей. Он сказал: «Даруй мне правдивое доброе слово среди последующих»',p)

    def test_p630_ends_next_citation_before_the_omitted_tail(self):
        p=self.pages['madarij-v2-p630-draft']
        self.assertIn('на месте правды» (54:54–55)',p)
        self.assertNotIn('перед Всемогущим Владыкой',p)
        self.assertIn('с помощью Аллаха, ради Него и в стремлении к Его довольству',p)
        self.assertIn('в земной и Последней жизни',p)
