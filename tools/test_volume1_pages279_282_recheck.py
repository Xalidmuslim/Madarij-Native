import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages279282(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']['ru']

    def test_degree_and_iteration(self):
        self.assertIn('второй порождает третий, третий — следующий, пока гибель не станет полной',self.row(279))
        self.assertIn('доволен им и упорствует в нём',self.row(280))

    def test_preserves_author_supplication_without_added_words(self):
        self.assertIn('Если Ты простишь меня… А если нет, право за Тобой',self.row(281))
        self.assertIn('моё невежество помогло мне в этом',self.row(281))

    def test_warning_not_option_to_justify_oneself(self):
        self.assertIn('Аллах предостерегает людей заранее и не оставляет им оправдания',self.row(282))
        self.assertIn('«Поэтому Он послал посланников с благой вестью и предостережением»',self.row(282))
