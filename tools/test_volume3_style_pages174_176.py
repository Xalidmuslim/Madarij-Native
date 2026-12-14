import json
from pathlib import Path
import unittest

class Volume3Style174To176Test(unittest.TestCase):
    def test_distinct_routes_and_statement_attribution(self):
        rows={x['id']:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('«Убеждённость — это раскрытие»',rows['v3-p174-02-ru'])
        self.assertIn('из самого сообщения и из доказательства его истинности',rows['v3-p176-02-ru'])
        self.assertIn('Амир ибн Абд Кайс',rows['v3-p176-02-ru'])
        self.assertIn('ни Али',rows['v3-p176-02-ru'])
