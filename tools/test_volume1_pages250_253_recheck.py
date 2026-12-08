import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages250253(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page, suffix=''):
        return self.pages[f'madarij-v1-p{page}-draft{suffix}']

    def test_exact_bounds_of_quoted_verses(self):
        p = self.row(253)
        self.assertIn('{وَكُنَّا نُكَذِّبُ بِيَوْمِ الدِّينِ (46) حَتَّى أَتَانَا الْيَقِينُ}', p['ar'])
        self.assertNotIn('الْخَائِضِينَ', p['ar'])
        self.assertIn('пока к нам не пришло несомненное» [аль-Муддассир: 46–47]', p['ru'])
        self.assertNotIn('не восстановлен', self.row(253,'-editor-note-01')['ru'])

    def test_distinguishes_prostration_from_worship(self):
        self.assertIn('земной поклон перед Адамом', self.row(251)['ru'])
        self.assertIn('поклоняться камням и идолам', self.row(251)['ru'])

    def test_editor_comments_removed_and_author_markers_restored(self):
        self.assertIn('Нет сомнения, что простые люди', self.row(250)['ru'])
        self.assertNotIn('по словам автора', self.row(252)['ru'])
        self.assertIn('Известно, что если попросить', self.row(252)['ru'])
