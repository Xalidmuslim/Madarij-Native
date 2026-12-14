import json
from pathlib import Path
import unittest
class Volume3Style234To236Test(unittest.TestCase):
    def test_poverty_does_not_exclude_wealth(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Такой нужде не противоречат ни достаток, ни имущество',rows['v3-p234-05-ru'])
        self.assertIn('{وَوَجَدَكَ عَائِلًا فَأَغْنَى}',rows['v3-p234-05-ru'])
        self.assertIn('Нужда навеки присуща моей сущности',rows['v3-p235-03-ru'])
        self.assertIn('пропитания дозволенным путём',rows['v3-p235-09-ru'])
        self.assertIn('то, чем он владеет, не владеет им',rows['v3-p236-03-ru'])
        self.assertIn('Внешне это неимение, а внутри — богатство',rows['v3-p236-05-ru'])
