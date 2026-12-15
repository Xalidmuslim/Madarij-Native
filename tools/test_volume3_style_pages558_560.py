import json
import unittest
from pathlib import Path


class UnveilingAndTimeTest(unittest.TestCase):
    def test_exact_direction_and_perceived_time(self):
        rows = {r['id']: r['ru'] for r in json.loads(Path('research/volume3/translation.json').read_text())['paragraphs']}
        def text(short):
            return rows[f'v3-p{short}-ru']
        self.assertIn('вариант «غَيْرَة»', text('558-01'))
        self.assertIn('не давать ей совершать то, что Он запретил', text('558-04'))
        self.assertIn('на ступени раскрытия, но это ещё не чистое обретение', text('559-04'))
        self.assertIn('он совсем перестаёт ощущать своё время', text('560-01'))
        self.assertIn('время со своим началом и концом', text('560-02'))
