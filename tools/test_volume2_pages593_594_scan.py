import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages593594ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p593_means_and_objects_are_distinct(self):
        p=self.pages['madarij-v2-p593-draft']
        self.assertIn('что из них выше и достойнее?',p)
        self.assertIn('сердцем, смиряясь и покоряясь',p)
        self.assertIn('Благодарят за милости, а не за сущностные качества.',p)
        self.assertNotIn('Неужели, увидев',p)

    def test_p594_relations_and_definition_keep_source_boundaries(self):
        p=self.pages['madarij-v2-p594-draft']
        self.assertIn('всё, за что благодарят, является и предметом хвалы, но не наоборот',p)
        self.assertIn('всяким способом, каким воздают хвалу, можно выразить и благодарность, но не наоборот',p)
        self.assertIn('поступать с этой милостью так, как Ему угодно',p)
        self.assertIn('К этому ведёт не всякое знание о ней',p)
        self.assertNotIn('за полученную пищу',p)
        self.assertTrue(p.endswith('он назвал некоторые из'))
