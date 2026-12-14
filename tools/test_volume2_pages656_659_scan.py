import json
from pathlib import Path
import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages656659ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,cls.report=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p656_657_keeps_four_pairs_and_restores_conditions_of_proximity(self):
        p,q=(self.pages[f'madarij-v2-p{n}-draft'] for n in (656,657))
        self.assertIn('Кого познал, что не замечает познания',p)
        self.assertIn('особую близость к языку и сердцу',q)
        self.assertIn('она обусловлена намерением и без него невозможна',q)

    def test_p658_659_preserves_reported_speech_and_original_conclusion(self):
        p,q=(self.pages[f'madarij-v2-p{n}-draft'] for n in (658,659))
        self.assertIn('Это мнение избрал наш шейх',p)
        self.assertIn('Твой Господь решает, что пожелает, а ангел записывает».',q)
        self.assertIn('Этого достаточно. У Аллаха ищут помощи.',q)

    def test_completed_main_text_has_no_unreviewed_printed_page_or_pair(self):
        pages=set()
        for f in Path('research/editorial/volume2').glob('batch*.json'):
            scope=json.loads(f.read_text())['scope']
            pages.update(range(scope['first_page'],scope['last_page']+1))
        self.assertEqual(pages,set(range(3,660)))
        self.assertEqual(self.report['reviewed_paragraphs'],len(self.pages))
        self.assertEqual(len(self.pages),676)
