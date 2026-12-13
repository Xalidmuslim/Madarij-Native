import json
from pathlib import Path
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus
class PrintedPages505And506(unittest.TestCase):
    def test_scoped_replacements(self):
        data=json.loads(Path('research/editorial/volume2/batch243_pages505_506.json').read_text())
        self.assertEqual(len(data['replacements']),9)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p505-draft','madarij-v2-p506-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        self.assertIn('Довольны ли вы решением Аллаха и Его предопределением?',pages['madarij-v2-p505-draft'])
        self.assertIn('одно из двух мнений',pages['madarij-v2-p506-draft'])
        self.assertTrue(pages['madarij-v2-p506-draft'].endswith('и сказал:'))
        self.assertTrue(pages['madarij-v2-p507-draft'].startswith('«Если спросят:'))
