import json
import unittest
from pathlib import Path

class Volume3Pages375To377(unittest.TestCase):
    def test_self_reproach_and_authors_reply_remain_distinct(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('от себя для себя', rows['v3-p375-01-ru'])
        self.assertIn('укорять себя', rows['v3-p375-07-ru'])
        self.assertIn('сторониться забвения', rows['v3-p376-04-ru'])
        self.assertIn('Говорили, что так можно объяснить', rows['v3-p377-03-ru'])
        self.assertIn('Твоя любовь к чему-либо ослепляет и оглушает', rows['v3-p377-03-ru'])
        self.assertTrue(rows['v3-p377-04-ru'].startswith('Однако хадис подразумевает не это.'))
        self.assertIn('любовь раба к Всевышнему Господу', rows['v3-p377-05-ru'])
