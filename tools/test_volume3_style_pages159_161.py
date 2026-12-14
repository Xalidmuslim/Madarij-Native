import json
from pathlib import Path
import unittest

class Volume3Style159To161Test(unittest.TestCase):
    def test_two_directions_of_the_appeal(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Посланник — тот, к кому обращаются', rows['v3-p160-04-ru'])
        self.assertIn('Посланник — тот, кто обращается', rows['v3-p160-05-ru'])
        self.assertIn('Под вопросом должны быть те мнения', rows['v3-p161-02-ru'])
