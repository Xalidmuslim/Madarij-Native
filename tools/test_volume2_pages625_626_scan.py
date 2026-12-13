import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages625626ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p625_restores_loneliness_and_unopens_next_page_transition(self):
        p=self.pages['madarij-v2-p625-draft']
        self.assertIn('Среди них он чувствует себя одиноко',p)
        self.assertIn('В ней есть благоговейный трепет',p)
        self.assertNotIn('[Господа]',p)
        self.assertTrue(p.endswith('то есть Господство Аллаха,'))

    def test_p626_preserves_verse_and_distinguishes_ends_and_no_end(self):
        p=self.pages['madarij-v2-p626-draft']
        self.assertTrue(p.startswith('предел всех стремлений, он приближается'))
        self.assertEqual(p.count('(53:42)'),1)
        self.assertIn('К Нему и сходятся все цели и все пределы.',p)
        self.assertIn('блаженство обитателей Рая возрастает непрестанно и без конца',p)
