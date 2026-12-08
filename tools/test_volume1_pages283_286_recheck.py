import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages283286(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']['ru']

    def test_author_voice_and_causal_scope(self):
        self.assertIn('Этот человек, не знающий Аллаха и Его Речи, солгал.',self.row(283))
        self.assertIn('а к шайтану — потому что он служит тому причиной.',self.row(284))
        self.assertIn('«Так Мы приукрасили каждой общине её дела»',self.row(284))

    def test_not_exalting_sin_and_no_extra_words_in_protected_quote(self):
        p=self.row(285)
        self.assertIn('Признаков подлинности таубы три: осознавать тяжесть проступка', p)
        self.assertIn('«У всякой истины есть действительность. Какова действительность твоей веры?»', p)

    def test_separates_signs_and_optional_reactions(self):
        self.assertIn('Человек может вздохнуть, а может и вновь почувствовать сильное влечение.',self.row(286))
