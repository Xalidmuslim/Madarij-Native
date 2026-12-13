import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Volume2Pages586589ScanTest(unittest.TestCase):
    def test_short_and_complete_verse_boundaries_and_printed_joins(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        a,b,c,d=(pages[f'madarij-v2-p{i}-draft'] for i in range(586,590))
        self.assertIn('«И благодарите Меня и не будьте неблагодарны Мне» (2:152)',a)
        self.assertIn('Так поминайте Меня',b)
        self.assertTrue(b.endswith('Ему сказали:'))
        self.assertTrue(c.startswith('«Ты делаешь это'))
        self.assertTrue(c.endswith('когда'))
        self.assertTrue(d.startswith('на нём становится заметен след корма.'))
        self.assertIn('«Сахихе» Муслима:',d)
        self.assertIn('Благодарность строится на пяти основах',d)
