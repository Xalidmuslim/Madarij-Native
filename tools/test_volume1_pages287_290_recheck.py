import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages287290(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']['ru']

    def test_removes_editorial_voice_without_changing_scriptural_quotes(self):
        p=self.row(287)
        self.assertIn('Сердце непременно разорвётся либо в этом мире, либо в будущем.',p)
        self.assertIn('«То есть разорвутся посредством таубы»',p)

    def test_exact_location_and_join_in_the_authors_supplication(self):
        self.assertIn('Вот мой лживый, грешный чуб перед Тобой.',self.row(288))
        self.assertTrue(self.row(288).endswith('Нет убежища и…'))
        self.assertTrue(self.row(289).startswith('…нет спасения от Тебя иначе как у Тебя.'))

    def test_retains_warning_and_meaning_of_excuse(self):
        self.assertIn('Слова «искать оправдания для других»',self.row(290))
        self.assertIn('довёл до него предупреждение и не оставил ему никаких оснований оправдываться',self.row(290))
