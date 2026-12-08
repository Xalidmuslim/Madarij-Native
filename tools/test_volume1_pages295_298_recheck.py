import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages295298(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _=reviewed_corpus()
        cls.pages={p['id']:p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self,page,suffix=''):
        return self.pages[f'madarij-v1-p{page}-draft{suffix}']

    def test_restores_both_exact_verse_fragments(self):
        p=self.row(296)
        self.assertIn('{وَاللَّهُ هُوَ الْغَنِيُّ الْحَمِيدُ} [فاطر: 15]', p['ar'])
        self.assertIn('{إِنَّ الْإِنْسَانَ لِرَبِّهِ لَكَنُودٌ} [العاديات: 6]', p['ar'])
        self.assertIn('«Поистине, человек крайне неблагодарен своему Господу» [аль-‘Адият, 100:6]',p['ru'])
        self.assertNotIn('سَلْ بَنِي إِسْرَائِيلَ',p['ar'])
        self.assertIn('Аят восстановлен по печатному изданию',self.row(296,'-editor-note-01')['ru'])

    def test_preserves_intentional_silence_and_author_images(self):
        self.assertIn('— если бы не…',self.row(296)['ru'])
        self.assertNotIn('удерживал язык',self.row(296)['ru'])
        self.assertIn('который считает себя обиженным, жалуется, укоряет и говорит',self.row(295)['ru'])
        self.assertIn('тянет на себя свою одежду',self.row(298)['ru'])
