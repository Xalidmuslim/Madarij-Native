import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Volume2Pages579582ScanTest(unittest.TestCase):
    def test_scoped_contrast_and_exact_transitions(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        a,b,c,d=(pages[f'madarij-v2-p{i}-draft'] for i in range(579,583))
        self.assertIn('Его имён, Его качеств и единобожия',a)
        self.assertTrue(a.endswith('Исполните нужду Моего раба'))
        self.assertTrue(b.startswith('и отложите её исполнение'))
        self.assertTrue(b.endswith('Кто хочет,'))
        self.assertTrue(c.startswith('чтобы Аллах ответил ему'))
        self.assertTrue(c.endswith('Не просили у Аллаха ничего'))
        self.assertTrue(d.startswith('более любимого Им'))
        self.assertIn('И содействие — от Аллаха.',d)
        self.assertIn('Автор «Маназиль» сказал:',d)
        self.assertIn('даже если его введут в Огонь',d)
