"""Preserve Ibn al-Qayyim's qualifiers, agents and limits of comparison."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class PraiseAndScopeTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (111,"если не во всех, хвала воздаётся Ему за Его действия."),
            (111,"то, на что направлены воля, воздействие и могущество, не может быть извечным."),
            (113,"на их врагов разгневался и объявил их заблудшими."),
            (114,"В его общине вернее всех ему следовали и повиновались его сподвижники и семейство."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("те, на кого пал гнев, — познавшие истину, но отвергшие её; и заблудшие — не распознавшие её",pages['madarij-v1-p112-draft'])
        self.assertIn("выдающихся таби‘инов, сказали: «Прямой путь",pages['madarij-v1-p113-draft'])
