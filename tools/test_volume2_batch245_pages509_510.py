import json
from pathlib import Path
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus, quoted_text
class PrintedPages509And510(unittest.TestCase):
    def test_scoped_replacements(self):
        data=json.loads(Path('research/editorial/volume2/batch245_pages509_510.json').read_text())
        self.assertEqual(len(data['replacements']),11)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p509-draft','madarij-v2-p510-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        self.assertIn('Он поклялся, что они не уверуют',pages['madarij-v2-p509-draft'])
        self.assertIn('боль и тому подобное',pages['madarij-v2-p510-draft'])
        for row in data['replacements']:
            self.assertEqual(quoted_text(row['find']),quoted_text(row['replace']))
