import json
from pathlib import Path
import unittest

class Volume3Style207To209Test(unittest.TestCase):
    def test_remembrance_roles_and_list_items(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('{إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ}',rows['v3-p207-02-ru'])
        self.assertIn('болезнь возвращается',rows['v3-p207-04-ru'])
        self.assertIn('поклонение сердца и языка, не ограниченное временем',rows['v3-p208-01-ru'])
        self.assertIn('А если не найдёте, знайте',rows['v3-p208-05-ru'])
        self.assertIn('Его коснулся человек',rows['v3-p209-02-ru'])
        self.assertIn('за поминание Его тем, что Сам поминает их',rows['v3-p209-11-ru'])
        self.assertIn('ключом к ним',rows['v3-p209-13-ru'])
