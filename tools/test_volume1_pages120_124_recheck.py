"""Preserve Ibn al-Qayyim's technical distinction and consequences of the trial."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class SupplicationAndTrialTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (121,"сопряжённом сочетании со слитным местоимением"),
            (122,"в полной мере обрести желаемое и чтобы легче было сделать то, что к нему ведёт."),
            (124,"станет ли он благодарить Меня — тогда Я дам ему ещё больше"),
            (124,"проявит ли он терпение — тогда Я дам ему во много раз больше того достатка"),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("Но нет!» [аль-Фаджр, 89:15–17].",pages['madarij-v1-p124-draft'])
