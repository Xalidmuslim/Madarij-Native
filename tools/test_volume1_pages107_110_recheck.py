"""Preserve Ibn al-Qayyim's contrasts and distinctions between knowing and acting."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class KingshipAndGuidanceTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (107,"не оценил Его по достоинству."),
            (108,"из совершенства Его владычества и власти."),
            (108,"в разные области своего царства, не царь."),
            (109,"Посланники необходимы для познания прямого пути. Оно зависит от них ещё больше"),
            (109,"они приняли Его послания и откликнулись на Его призыв."),
            (110,"знают ли люди истину и поступают ли в соответствии с ней."),
            (110,"отрицать и сотворение, и повеление."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("Одни знают истину и действуют в соответствии с ней — это облагодетельствованные. Другие знают её, но сознательно противятся ей — это те, на кого пал гнев. Третьи не знают её — это заблудшие.",pages['madarij-v1-p110-draft'])
