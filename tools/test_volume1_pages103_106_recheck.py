"""Preserve Ibn al-Qayyim's agents, recipients and the scope of mercy."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class MercyAndExplicitSpeechTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (103,"необходимо следуют из Его воли, желания, владычества и господства."),
            (104,"Он милует и что Его милость всеобъемлюща."),
            (105,"а перед теми, кто способен понять, говорят прямо."),
            (105,"в этом отношении превосходил бы такого владыку в совершенстве."),
            (106,"Невозможно проявить милость к тому, кого не знаешь."),
            (106,"наставить просящего и ответить ему."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("«Неужели Тот, Кто творит, подобен тому, кто не творит?",pages['madarij-v1-p105-draft'])
