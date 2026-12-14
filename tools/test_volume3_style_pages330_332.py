import json
from pathlib import Path
import unittest


class Volume3Style330To332Test(unittest.TestCase):
    def test_sakinah_is_granted_and_quoted_with_limits(self):
        rows = {x['id'][4:-3]: x['ru'] for x in json.loads(
            Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('это дар, а не то, что человек приобретает', rows['331-03'])
        self.assertIn('Аллах был доволен верующими', rows['331-08'])
        self.assertIn('гордое упрямство времён невежества', rows['332-01'])
        self.assertIn('и далее до конца аята', rows['332-01'])
        self.assertIn('Я слышал, как он рассказывал', rows['332-03'])
        self.assertIn('навязывали им свои условия', rows['332-06'])
