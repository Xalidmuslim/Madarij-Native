"""Preserve Ibn al-Qayyim's parallel superlatives and term repetition."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class SupplicationAndTerminologyTest(unittest.TestCase):
    def test_supplication_parallel_and_volition(self):
        corpus,_=reviewed_corpus()
        paragraphs={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        self.assertIn('следует просьба о наставлении: это самая важная из просьб и самое плодотворное из устремлений.', paragraphs['madarij-v1-p037-draft'])
        self.assertIn('единобожием намерения и воли, поскольку связан с намерением и волей', paragraphs['madarij-v1-p038-draft'])
