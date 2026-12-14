import json
from pathlib import Path
import unittest

class Volume3StylePages366To368Test(unittest.TestCase):
    def test_journey_commercial_metaphor_and_exact_verses(self):
        path = Path(__file__).resolve().parents[1] / 'research' / 'volume3' / 'translation.json'
        data = {r['id']: r for r in json.loads(path.read_text())['paragraphs']}
        def text(page, no, lang='ru'):
            return data[f'v3-p{page}-{no:02}-ru'][lang]
        self.assertIn('на несколько переходов обогнали караван', text(366, 2))
        self.assertIn('приходишь первым', text(366, 3))
        self.assertNotIn('избалованный', text(366, 3))
        self.assertIn('не стала товаром без спроса', text(367, 4))
        self.assertIn('по одному их слову', text(368, 2))
        self.assertIn('{قل إن كنتم تحبون الله فاتبعوني يحببكم الله}', text(368, 2))
        self.assertIn('{يجاهدون في سبيل الله ولا يخافون لومة لائم}', text(368, 3))
        self.assertIn('{إن الله اشترى من المؤمنين أنفسهم وأموالهم}', text(368, 4))
        self.assertIn('из Своей милости» (3:169–170)', text(368, 6))
