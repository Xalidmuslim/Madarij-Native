import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages644647ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p644_645_keeps_body_heart_contrast_and_prompting(self):
        self.assertIn('побуждения к нарушению завета',self.pages['madarij-v2-p644-draft'])
        self.assertIn('присутствует телом, но не сердцем и духом',self.pages['madarij-v2-p645-draft'])

    def test_p646_647_keep_speakers_and_criterion_for_using_concessions(self):
        p=self.pages['madarij-v2-p646-draft']
        q=self.pages['madarij-v2-p647-draft']
        self.assertIn('Один из сподвижников, да будет доволен им Аллах, перед смертью сказал',p)
        self.assertIn('считает скудным свой запас на путь',q)
        self.assertIn('принять облегчение и есть сама правдивость',q)
