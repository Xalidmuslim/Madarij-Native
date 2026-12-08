import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages271274(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page, suffix=''):
        return self.pages[f'madarij-v1-p{page}-draft{suffix}']

    def test_exact_arabic_and_unchanged_russian_verse(self):
        p=self.row(273)
        self.assertIn('شَيْئًا قَلِيلًا} [الإسراء: 74]',p['ar'])
        self.assertNotIn('{(73)',p['ar'])
        self.assertIn('ты едва не склонился бы к ним немного»',p['ru'])
        self.assertIn('в русском переводе слово уже было',self.row(273,'-editor-note-01')['ru'])

    def test_keeps_modality_and_metaphor(self):
        ru=self.row(272)['ru']
        self.assertIn('Возможно и другое толкование',ru)
        self.assertIn('лекарство и тем вывел из него смертельный недуг',ru)

    def test_keeps_carrying_repentance_into_next_stage(self):
        self.assertIn('возьмёт покаяние с собой в путь и поселится вместе с ним',self.row(274)['ru'])
