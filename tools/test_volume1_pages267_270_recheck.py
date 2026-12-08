import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages267270(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_allowed_blessings_and_hadith_unchanged(self):
        ru=self.row(267)['ru']
        self.assertIn('отказываясь от благ, которые Аллах дозволил Своим рабам',ru)
        self.assertIn('Кто отворачивается от моей Сунны, тот не из меня»',ru)

    def test_soul_not_deeds_and_open_qualification(self):
        self.assertIn('хорошее мнение о душе',self.row(268)['ru'])
        self.assertTrue(self.row(270)['ru'].startswith('…и каковы условия этого служения.'))
        self.assertIn('возможно, имеется в виду',self.row(270)['ru'])

    def test_keeps_two_distinct_verbs(self):
        self.assertIn('не решился бы так служить и не счёл бы такое служение подобающим',self.row(268)['ru'])
