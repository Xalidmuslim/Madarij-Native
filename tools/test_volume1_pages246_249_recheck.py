import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages246249(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page, suffix=''):
        return self.pages[f'madarij-v1-p{page}-draft{suffix}']

    def test_completed_verse_and_existing_note(self):
        p = self.row(246)
        self.assertIn('{بِقِيعَةٍ يَحْسَبُهُ الظَّمْآنُ مَاءً', p['ar'])
        self.assertIn('وَاللَّهُ سَرِيعُ الْحِسَابِ} [النور: 39]', p['ar'])
        self.assertIn('Аллах скор в расчёте» [ан-Нур: 39]', p['ru'])
        self.assertNotIn('لم', self.row(246,'-editor-note-01')['ar'])
        self.assertNotIn('не восстановлено', self.row(246,'-editor-note-01')['ru'])

    def test_narrator_not_mistaken_for_author(self):
        self.assertIn('По их словам, если бы Ему были ненавистны эти поступки', self.row(247)['ru'])

    def test_worship_and_prohibition_at_page_break(self):
        self.assertIn('соблюдать Его запреты', self.row(248)['ru'])
        self.assertTrue(self.row(249)['ru'].startswith('Он ненавидит, быть на стороне'))

    def test_preserved_parallel_conclusion(self):
        self.assertIn('каждая достигает полноты лишь с другой, и служение достигает полноты только при их сочетании.', self.row(249)['ru'])
