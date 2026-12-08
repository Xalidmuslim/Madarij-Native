"""Preserve authorial wording, including the distinction between kinds of speech."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VengeanceAndRevelationTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        self.assertIn('момент возмездия тем',p['madarij-v1-p056-draft'])
        self.assertIn('толкование му‘аттиля, джахмитов, мутазилитов и других',p['madarij-v1-p057-draft'])
        self.assertIn('откровение отличается от особой речи без посредника и вместе с тем является одним из видов речи в широком смысле',p['madarij-v1-p059-draft'])
