"""Preserve attribution, actual agency, and the strength of the conclusion."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class AttributionAndAgencyTest(unittest.TestCase):
    def test_exact_local_changes(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        for n,s in [
            (99,"Зороастрийцы утверждают наряду с Аллахом другого творца, хотя и не говорят, что он равен Ему."),
            (99,"не Он сделал людей совершающими эти действия."),
            (99,"они сами сделали себя желающими, обладающими волей и действующими."),
            (100,"Если бы оно находилось в их власти, а не во власти Всевышнего, они не просили бы Его о нём."),
            (102,"Это одно из самых немыслимых утверждений."),
        ]:
            with self.subTest(page=n):
                self.assertIn(s,pages[f'madarij-v1-p{n:03}-draft'])
        self.assertIn("тауфик (содействие), дарование способности…",pages['madarij-v1-p100-draft'])
        self.assertTrue(pages['madarij-v1-p101-draft'].startswith("…и то, что Он действительно делает их"))
