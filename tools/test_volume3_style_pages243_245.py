import json
from pathlib import Path
import unittest
class Volume3Style243To245Test(unittest.TestCase):
    def test_definitions_and_printed_formula(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('сохранить это у себя',rows['v3-p243-03-ru'])
        self.assertIn('и приобретения, и отказа',rows['v3-p243-05-ru'])
        self.assertIn('созерцая Его благодать',rows['v3-p244-01-ru'])
        self.assertIn('созерцания своих стоянок',rows['v3-p244-01-ru'])
        self.assertIn('не стремится вызвать намеренно',rows['v3-p245-02-ru'])
        self.assertIn('Так человек исполняет слова {إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ}',rows['v3-p245-06-ru'])
        self.assertIn('брать её за мерило',rows['v3-p245-08-ru'])
