import json
from pathlib import Path
import unittest

class Volume3Style216To218Test(unittest.TestCase):
    def test_remembrance_reports_and_dual_comparisons(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Вели мне делать то, за что я смогу держаться',rows['v3-p216-02-ru'])
        self.assertIn('какое раб отводит Ему у себя',rows['v3-p216-03-ru'])
        self.assertIn('в «Аль-Муснаде»',rows['v3-p216-03-ru'].replace('В «','в «',1))
        self.assertIn('это ровные земли',rows['v3-p217-01-ru'])
        self.assertIn('И не ожить им до Воскресения',rows['v3-p217-04-ru'])
        self.assertIn('он полюбит Меня, и Я полюблю его',rows['v3-p218-05-ru'])
        self.assertIn('которую ты оказываешь самому себе',rows['v3-p218-08-ru'])
