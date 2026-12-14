import json
from pathlib import Path
import unittest

class Volume3Style270To272Test(unittest.TestCase):
    def test_limit_of_knowledge_and_attributed_advice(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('следует по стопам Посланника',rows['270-04'])
        self.assertIn('не знает Коран наизусть',rows['270-05'])
        self.assertIn('ограничено Писанием и Сунной',rows['270-05'])
        self.assertIn('Абу Язид',rows['271-05'])
        self.assertIn('не стал просить',rows['272-03'])
        self.assertIn('исполняет веления, избегает запретного, хранит установленные пределы',rows['272-04'])
