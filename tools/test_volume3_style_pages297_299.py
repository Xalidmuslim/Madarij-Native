import json
from pathlib import Path
import unittest

class Volume3Style297To299Test(unittest.TestCase):
    def test_speakers_and_direction_and_rabb(self):
        rows={x['id'][4:-3]:x['ru'] for x in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        self.assertIn('а воля — тому, чего желают',rows['297-01'])
        self.assertIn('Другое толкование относит слова',rows['297-07'])
        self.assertIn('подлежащему глагола «призываю»',rows['297-07'])
        self.assertIn('ты сам, следуя руководству другого',rows['298-03'])
        self.assertIn('пребывает благодаря своему Господу',rows['299-01'])
        self.assertNotIn('остались благочестие',rows['299-01'])
