from pathlib import Path
import json
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus
class PrintedPages503And504(unittest.TestCase):
    def test_exact_pages_and_distinctions(self):
        data=json.loads(Path('research/editorial/volume2/batch242_pages503_504.json').read_text())
        self.assertEqual(len(data['replacements']),10)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p503-draft','madarij-v2-p504-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        a,b=(pages['madarij-v2-p%d-draft'%i] for i in [503,504])
        self.assertIn('запретным или нежелательным',a)
        self.assertIn('выбор в этом деле» (33:36)',a)
        self.assertIn('Первые вывели эти поступки',b)
        self.assertIn('Вторые остались довольны',b)
