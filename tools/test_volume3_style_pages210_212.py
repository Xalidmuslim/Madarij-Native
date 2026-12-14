import json
from pathlib import Path
import unittest

class Volume3Style210To212Test(unittest.TestCase):
    def test_remembrance_roles_verse_scope_and_hajj_wording(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Его ангелы молятся за вас, чтобы Он вывел вас',rows['v3-p210-04-ru'])
        self.assertIn('وَخِيفَةً}',rows['v3-p210-04-ru'])
        self.assertNotIn('وَدُونَ الْجَهْرِ',rows['v3-p210-04-ru'])
        self.assertIn('что поминает Аллах, а в первом — что поминают Аллаха',rows['v3-p211-05-ru'])
        self.assertIn('в молитве две великие пользы',rows['v3-p211-07-ru'])
        self.assertIn('хождение между ас-Сафой и аль-Марвой',rows['v3-p212-08-ru'])
        self.assertIn('وَعَلَى جُنُوبِهِمْ}',rows['v3-p212-07-ru'])
