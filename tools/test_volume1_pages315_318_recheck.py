import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages315318(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        corpus, _ = reviewed_corpus()
        cls.rows={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}

    def row(self,p):
        return self.rows[f'madarij-v1-p{p}-draft']

    def test_317_parallel_and_protected_image(self):
        p=self.row(317)
        self.assertIn('самодовольства и забвение милости',p)
        self.assertIn('как небо от земли', p)
        self.assertIn('проявляется зависть шайтана', p)

    def test_318_exact_target_of_repentance(self):
        p=self.row(318)
        self.assertIn('человек приписывает покаяние себе',p)
        self.assertIn('но забывает о милости Аллаха к нему',p)
        self.assertIn('ни самим покаянием, ни его частью, ни его условием',p)
