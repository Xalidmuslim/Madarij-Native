import json
from pathlib import Path
import unittest

class Volume3Style300To302Test(unittest.TestCase):
    def test_speakers_and_poetry(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('распознавание взглядом',rows['300-04'])
        self.assertIn('Аллах поставил в зависимость от Своей воли',rows['300-05'])
        self.assertIn('каждое её слово взвешено',rows['301-02'])
        self.assertTrue(rows['301-04'].startswith('Третий'))
        self.assertIn('У ат-Тирмизи передан хадис Абу Саида',rows['301-05'])
        self.assertIn('модель «фа‘иля»',rows['302-06'])
        self.assertIn('о скрытых помыслах людей',rows['302-09'])
