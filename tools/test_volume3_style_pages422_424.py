import json
import unittest
from pathlib import Path

class Volume3Pages422To424(unittest.TestCase):
    def test_quotes_like_criticism_not_attributed_to_author(self):
        rows={r['id']:r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('Рабу важнее остерегаться самого себя',rows['v3-p422-03-ru'])
        self.assertIn('поминать Аллаха, Возлюбленного',rows['v3-p422-07-ru'])
        self.assertIn('Так я своей бородой откупился',rows['v3-p423-02-ru'])
        self.assertIn('рвёт одежду». То есть',rows['v3-p423-03-ru'])
        self.assertIn('{وإن من شيء إلا يسبح بحمده}',rows['v3-p424-02-ru'])
        self.assertIn('Кто-то из невежд',rows['v3-p424-06-ru'])
