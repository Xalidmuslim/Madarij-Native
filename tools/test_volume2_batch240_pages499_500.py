from pathlib import Path
import json
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus, quoted_text

class PrintedPages499And500(unittest.TestCase):
    def test_scoped_replacements_and_unchanged_quotes(self):
        manifest = Path('research/editorial/volume2/batch240_pages499_500.json')
        data = json.loads(manifest.read_text())
        self.assertEqual(len(data['replacements']), 10)
        self.assertEqual(set(data['reviewed_paragraph_ids']), {'madarij-v2-p499-draft','madarij-v2-p500-draft'})
        all_text,_ = reviewed_corpus()
        pages = {p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        for row in data['replacements']:
            self.assertEqual(quoted_text(row['find']), quoted_text(row['replace']))
            self.assertIn(row['replace'], pages[row['paragraphId']])

    def test_taste_sweetness_and_printed_prayer_are_distinct(self):
        all_text,_ = reviewed_corpus()
        pages = {p['id']:p['ru'] for c in all_text['chapters'] for p in c['paragraphs']}
        p = pages['madarij-v2-p500-draft']
        self.assertIn('Одно — ощутить сладость, другое — почувствовать вкус.', p)
        self.assertIn('И к Аллаху обращаются за помощью.', p)
        self.assertIn('Мухаммадом как Пророком', p)
        self.assertNotIn('её радостное внутреннее переживание', p)
