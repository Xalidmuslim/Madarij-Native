import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages327330(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n,suffix=''):
        return self.rows[f'madarij-v1-p{n}-draft{suffix}']

    def test_327_limits_of_the_authors_verse_excerpt(self):
        p=self.row(327)
        self.assertIn('{لِيَهْلِكَ مَنْ هَلَكَ عَنْ بَيِّنَةٍ',p['ar'])
        self.assertIn('لَسَمِيعٌ عَلِيمٌ} [الأنفال: 42]',p['ar'])
        self.assertNotIn('{مَفْعُولًا',p['ar'])
        self.assertIn('«Чтобы погибший погиб при ясном доказательстве',p['ru'])
        self.assertIn('Слышащий, Знающий» [аль-Анфаль: 42]',p['ru'])
        self.assertIn('Такова версия Муслима.',p['ru'])
        self.assertNotIn('требуется сверка',self.row(327,'-editor-note-02')['ru'])

    def test_author_claims_not_reframed_as_commentary(self):
        self.assertIn('Известно, что гнев может лишить человека осознанного намерения',self.row(328)['ru'])
        self.assertIn('обращался к ним и говорил с ними',self.row(329)['ru'])
        self.assertIn('показал его превосходство над ангелами',self.row(330)['ru'])
