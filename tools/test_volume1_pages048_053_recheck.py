"""Protect the direction of the argument and the original anaphora."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class MercyAndPurposeTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [
            (49,'что Он совершает Свои деяния ради целей, достойных хвалы'),
            (50,'на наличие самого качества, на проявление его действия и на его связь с теми, кого оно касается'),
            (52,'как из них следуют сотворение и повеление, награда и наказание'),
            (53,'а милость связывает Его с Его рабами.'),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
        para=p['madarij-v1-p053-draft'].split('Милость же',1)[1].split('Соединение Его господства',1)[0]
        self.assertEqual(para.lower().count('по своей милости'),4)
