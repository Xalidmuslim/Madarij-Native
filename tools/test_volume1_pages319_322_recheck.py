import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages319322(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def test_author_argument_and_images(self):
        p=lambda n: self.rows[f'madarij-v1-p{n}-draft']
        self.assertIn('можно понять лишь в одном из этих двух смыслов',p(319))
        self.assertIn('Однако возможен и третий',p(319))
        self.assertIn('его чуб в руке другого',p(321))
        self.assertTrue(p(321).endswith('в руке…'))
        self.assertTrue(p(322).startswith('…Могущественного, Достохвального.'))
        self.assertIn('Изъян греха и унижение, которое он несёт',p(322))
