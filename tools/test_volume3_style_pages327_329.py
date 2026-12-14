import json
from pathlib import Path
import unittest


class Volume3Style327To329Test(unittest.TestCase):
    def test_promised_rights_and_distinction_from_predestined_sin(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('из преданий сынов Исраиля', rows['327-06'])
        self.assertIn('Он Сам обязался соблюдать эти права', rows['328-02'])
        self.assertIn('не рабы возложили на Него такую обязанность', rows['328-02'])
        self.assertIn('предопределил эти грехи, но не избрал их для раба', rows['329-02'])
        self.assertIn('Противиться грехам', rows['329-02'])
