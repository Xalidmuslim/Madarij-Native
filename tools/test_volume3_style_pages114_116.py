import json
from pathlib import Path
import unittest

class Volume3Style114To116Test(unittest.TestCase):
    def test_joy_and_determination_are_not_confused(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('не годится ни эта несдержанность',rows['v3-p114-05-ru'])
        self.assertIn('Если под непринуждённостью имеется в виду это, мы этого не отрицаем.',rows['v3-p115-02-ru'])
        self.assertIn('твёрдо намереваться, добровольно или под принуждением',rows['v3-p116-04-ru'])
        self.assertIn('можно ли сказать, что принуждаемый делает выбор?',rows['v3-p116-07-ru'])
