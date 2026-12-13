import json
from pathlib import Path
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus
class PrintedPages511And512(unittest.TestCase):
    def test_scoped_replacements(self):
        data=json.loads(Path('research/editorial/volume2/batch246_pages511_512.json').read_text())
        self.assertEqual(len(data['replacements']),9)
        self.assertEqual(set(data['reviewed_paragraph_ids']),{'madarij-v2-p511-draft','madarij-v2-p512-draft'})
        all_text,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        self.assertIn('потому что относятся к нему с разных сторон',pages['madarij-v2-p511-draft'])
        self.assertIn('Аллах увёл бы вас и привёл бы людей',pages['madarij-v2-p512-draft'])
        self.assertNotIn('Клянусь',pages['madarij-v2-p512-draft'])
