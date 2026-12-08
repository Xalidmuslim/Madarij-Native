import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages291294(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']['ru']

    def test_restores_agency_and_the_reason_for_warning(self):
        p=self.row(291)
        self.assertIn('предварять взыскание предупреждением',p)
        self.assertIn('того Аллах введёт в Рай; кто ослушается, того Он введёт в Огонь',p)
        self.assertIn('Он призовёт людей пасть ниц перед Ним',self.row(292))

    def test_restores_the_full_image_without_changing_poetry(self):
        self.assertIn('они служат мишенями для этих стрел, и те никогда не промахиваются',self.row(293))
        self.assertIn('«Берегись, берегись намокнуть в воде!»',self.row(293))
        self.assertIn('Кто же был Иблисом для самого Иблиса?',self.row(294))
