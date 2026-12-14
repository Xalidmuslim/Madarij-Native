import json
from pathlib import Path
import unittest

class Volume3Style198To200Test(unittest.TestCase):
    def test_literal_meaning_indirect_inference_and_prayer_contrast(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('справедливо с ещё большим основанием',rows['v3-p198-01-ru'])
        self.assertIn('перед нами сообщение, а не запрет',rows['v3-p198-06-ru'])
        self.assertIn('مَا يَسْتَطِيعُونَ}',rows['v3-p198-07-ru'])
        self.assertIn('مُكَرَّمَةٍ مَرْفُوعَةٍ',rows['v3-p199-02-ru'])
        self.assertIn('Малик, да будет доволен им Аллах',rows['v3-p199-03-ru'])
        self.assertIn('своим косвенным указанием',rows['v3-p199-06-ru'])
        self.assertIn('даже если её уже не нужно возмещать',rows['v3-p200-03-ru'])
