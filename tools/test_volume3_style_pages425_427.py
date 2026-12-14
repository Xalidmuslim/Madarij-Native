import json
import unittest
from pathlib import Path

class Volume3Pages425To427(unittest.TestCase):
    def test_literal_ayah_separate_from_explanation(self):
        rows={r['id']:r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('из одной ниши светильника',rows['v3-p425-02-ru'])
        self.assertIn('стал проводить по их голеням и шеям',rows['v3-p425-04-ru'])
        self.assertNotIn('мечом',rows['v3-p425-04-ru'])
        self.assertIn('мечом',rows['v3-p425-05-ru'])
        self.assertIn('{وفي ذلك فليتنافس المتنافسون}',rows['v3-p426-04-ru'])
        self.assertNotIn('ختامه',rows['v3-p426-04-ru'])
        self.assertIn('возвращает утраченное, восполняет упущенное',rows['v3-p426-08-ru'])
        self.assertIn('из постоянных чтений и поминаний', rows['v3-p427-01-ru'])
