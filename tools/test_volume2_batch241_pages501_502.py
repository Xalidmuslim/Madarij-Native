from pathlib import Path
import json
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus
class PrintedPages501And502(unittest.TestCase):
    def test_exact_pages_and_citations(self):
        manifest=Path('research/editorial/volume2/batch241_pages501_502.json')
        data=json.loads(manifest.read_text())
        self.assertEqual(len(data['replacements']),9)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p501-draft','madarij-v2-p502-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        a,b=(pages['madarij-v2-p%d-draft'%i] for i in [501,502])
        self.assertIn('«Аллах сказал:',a)
        self.assertIn('они довольны Им» (58:22)',a)
        self.assertIn('Мухаммадом как Пророком',a)
        self.assertIn('с довольством самим предопределением',b)
        self.assertTrue(a.endswith('…') and b.startswith('…как'))
