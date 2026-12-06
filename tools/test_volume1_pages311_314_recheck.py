import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages311314(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self, p, suffix=''):
        return self.pages[f'madarij-v1-p{p}-draft{suffix}']

    def test_verse_translation_and_source_reference_stay_together(self):
        p310, p311 = self.row(310), self.row(311)
        self.assertTrue(p310['ar'].endswith('{وَمَا'))
        self.assertTrue(p311['ar'].startswith('ظَلَمْنَاهُمْ'))
        self.assertNotIn('Мы не поступили', p310['ru'])
        self.assertTrue(p311['ru'].startswith('«Мы не поступили с ними несправедливо, но они сами были несправедливы» [аз-Зухруф, 43:76].'))
        self.assertIn('Русский перевод аята дан здесь целиком вместе со ссылкой.', self.row(311, '-editor-note-01')['ru'])

    def test_author_argument_not_only_reworded(self):
        self.assertIn('Так предопределение отражают предопределением.', self.row(311)['ru'])
        self.assertIn('способен действовать и у него есть средства', self.row(313)['ru'])
        self.assertIn('покаяние приносят и внешний, и внутренний почёт', self.row(314)['ru'])
