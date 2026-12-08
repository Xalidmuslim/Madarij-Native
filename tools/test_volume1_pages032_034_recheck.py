"""Preserve Ibn al-Qayyim's distinctions and repeated turning image."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class CompanionAndTurningTest(unittest.TestCase):
    def test_exact_disagreement_and_causative_turning(self):
        corpus,_=reviewed_corpus()
        paragraphs={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        self.assertIn('и не придаёт значения тому, что с ним расходятся те, кто уклонился от этого пути',paragraphs['madarij-v1-p032-draft'])
        self.assertIn('Если человек обернётся к нему, это даст шайтану надежду овладеть им,',paragraphs['madarij-v1-p033-draft'])
        self.assertIn('не оборачивайся: стоит тебе обернуться',paragraphs['madarij-v1-p033-draft'])
        self.assertIn('Газель бегает быстрее собаки, но, почувствовав погоню, оборачивается',paragraphs['madarij-v1-p034-draft'])
