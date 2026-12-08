"""Preserve the accepted antecedent and check authorial contrast and scope."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class ClarificationAndSpeechTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [[39,"А с некоторыми из них Он говорил через Своего посланника из числа ангелов; это пророки, мир им."],[65,"Где в этой суре ты найдёшь сообщение о том, что его срок настал, если не обладать таким особым пониманием?"],[66,"Первое — неверие упрямого отвержения, второе — неверие запечатанного сердца."]]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
        self.assertIn('Со всеми прочими рабами Он говорил через Своих посланников:',p['madarij-v1-p040-draft'])
