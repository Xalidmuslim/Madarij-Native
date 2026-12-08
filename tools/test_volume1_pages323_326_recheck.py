import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages323326(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,n):
        return self.rows[f'madarij-v1-p{n}-draft']

    def test_preserve_author_causal_and_hypothetical_language(self):
        self.assertIn('Если он утратит это состояние',self.row(323))
        self.assertIn('вследствие совершённого греха, более угодны Аллаху, а для раба лучше и полезнее',self.row(323))
        self.assertNotIn('по автору',self.row(323))
        self.assertIn('добровольное смирение',self.row(324))
        self.assertIn('Если представить, что живых существ вообще нет',self.row(326))
        self.assertIn('Если бы вы не грешили, Аллах увёл бы вас',self.row(326))
