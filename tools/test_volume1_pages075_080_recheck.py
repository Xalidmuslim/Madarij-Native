"""Preserve Ibn al-Qayyim's modality and the object of spying."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class InnerSpeechAndLimitsTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [[77,"Случается, что дух освобождается от отвлекающих воздействий, и тогда внутренние смыслы принимают"],[78,"например, чтобы выслеживать чужие тайны, которые Аллах запретил выведывать и разыскивать"]]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
