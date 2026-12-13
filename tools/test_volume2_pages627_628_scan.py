import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages627628ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p627_author_sentence_not_inside_verse(self):
        p=self.pages['madarij-v2-p627-draft']
        self.assertIn('праведниками». Они и есть те, кто составляет высшее собрание. «Как прекрасны эти спутники!» (4:69)',p)
        self.assertIn('из неё берут начало все стоянки идущих',p)
        self.assertEqual(p.count('(9:119)'),1)

    def test_p628_explicit_faith_and_falsehood_and_citation_boundary(self):
        p=self.pages['madarij-v2-p628-draft']
        self.assertIn('Вера и ложь не соединяются иначе как противоборствуя друг другу',p)
        self.assertIn('Аллах изгладил худшее',p)
        self.assertEqual(p.count('(2:177)'),1)
        self.assertTrue(p.endswith('их…» (39:33–35).'))
