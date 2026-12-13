import json
from pathlib import Path
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus
class PrintedPages507And508(unittest.TestCase):
    def test_scoped_replacements(self):
        data=json.loads(Path('research/editorial/volume2/batch244_pages507_508.json').read_text())
        self.assertEqual(len(data['replacements']),9)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p507-draft','madarij-v2-p508-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        self.assertIn('помимо Него”» (16:35)',pages['madarij-v2-p507-draft'])
        self.assertIn('и опору веры.',pages['madarij-v2-p508-draft'])
        self.assertNotIn('нравственного одобрения',pages['madarij-v2-p508-draft'])
