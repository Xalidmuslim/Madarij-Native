import json
from pathlib import Path
import unittest

class Volume3Style183To185Test(unittest.TestCase):
    def test_purpose_pastoral_language_and_quran_spans(self):
        rows={x['id']:x for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('чего Он хотел от них', rows['v3-p183-01-ru']['ru'])
        self.assertIn('не в единобожии господства', rows['v3-p183-01-ru']['ru'])
        self.assertIn('Второе — свидетельство состояния', rows['v3-p185-04-ru']['ru'])
        self.assertIn('как будто',rows['v3-p185-02-ru']['ru'].replace('ему кажется, будто','как будто'))
        ref=rows['v3-p184-03-ru']['ru']
        self.assertIn('فَإِنِّي قَرِيبٌ',ref)
        self.assertIn('إِذَا دَعَانِ}',ref)
        self.assertNotIn('فَلْيَسْتَجِيبُوا',ref)
        self.assertIn('Их фана', rows['v3-p183-01-ru']['ru'])

    def test_comparison_order_remains_disclosed_as_a_textual_variant(self):
        rows = {x['id']: x for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        row = rows['v3-p183-03-ru']
        self.assertIn('أحوالهم إلى أحوال من بعدهم', row['ar'])
        self.assertIn('أحوال من بعدهم الصحيحة الكاملة إلى أحوالهم', row['translation_source_reading_ar'])
        self.assertTrue(row['ru'].startswith('Самые правильные и совершенные состояния тех, кто пришёл после них'))
        self.assertEqual('source_variant', row['editorial_notes'][0]['kind'])
        self.assertIn('в основной рукописи', row['editorial_notes'][0]['ru'])
