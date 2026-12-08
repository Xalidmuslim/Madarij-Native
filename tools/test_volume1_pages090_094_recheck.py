"""Preserve Ibn al-Qayyim's imagery and grammar across pages."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class ExperienceAndImageryTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [[91,"и от того, поддаётся ли рассечению то, по чему он ударяет."],[92,"и боль уходила, словно падал камешек."],[93,"…Его обещаний и угроз, а также истин веры"]]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
        self.assertTrue(p['madarij-v1-p092-draft'].endswith('Его велений и запретов…'))
