import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages339341(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus,_=reviewed_corpus()
        cls.rows={p['id']:p for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n,s=''):
        return self.rows[f'madarij-v1-p{n}-draft{s}']

    def test_author_voice_and_discrete_commands(self):
        self.assertIn('Признание этих качеств не влечёт ничего недопустимого',self.row(339)['ru'])
        self.assertIn('что ему велено и что запрещено',self.row(340)['ru'])

    def test_6_131_completion(self):
        p=self.row(341)
        self.assertIn('وَأَهْلُهَا غَافِلُونَ} [الأنعام: 131]',p['ar'])
        self.assertIn('пока их жители были беспечны» [аль-Ан‘ам: 131]',p['ru'])
        self.assertNotIn('требуется сверка',self.row(341,'-editor-note-01')['ru'])
