import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages638640ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p638_639_keep_distinct_historical_explanations(self):
        p=self.pages['madarij-v2-p638-draft']
        q=self.pages['madarij-v2-p639-draft']
        self.assertIn('этот аят был чудом Пророка: он бросил вызов',p)
        self.assertIn('грехов, которые совершили их руки',p)
        self.assertEqual(p.count('(2:94)'),1)
        self.assertEqual(p.count('(2:95)'),1)
        self.assertIn('Этого никто из них не сделал при жизни Пророка',q)
        self.assertIn('Именно это толкование мы избираем',q)

    def test_p640_keeps_al_muhasibi_speech_and_does_not_upgrade_attribution(self):
        p=self.pages['madarij-v2-p640-draft']
        self.assertIn('сообщении, переданном как Божественное обращение',p)
        self.assertIn('того Я открыто',p)
        self.assertIn('это не один из признаков правдивейших»',p)
        self.assertNotIn('Такое самолюбование',p)
