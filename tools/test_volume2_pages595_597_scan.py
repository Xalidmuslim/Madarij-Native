import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus

class Pages595597ScanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        d,_=reviewed_corpus()
        cls.pages={p['id']:p['ru'] for c in d['chapters'] for p in c['paragraphs']}

    def test_p595_sequence_and_example_remain_on_print_page(self):
        p=self.pages['madarij-v2-p595-draft']
        self.assertIn('познание милости, затем принятие милости, затем хвала за неё',p)
        self.assertIn('«А о милости твоего Господа рассказывай» (93:11)',p)
        self.assertTrue(p.endswith('«Аллах даровал мне то-то и то-то».'))

    def test_quote_flows_across_pages_596_597(self):
        a,b=[self.pages[f'madarij-v2-p{p}-draft'] for p in (596,597)]
        self.assertIn('он не найдёт, чем воздать',a)
        self.assertIn('не рассказывать о ней — неблагодарность',a)
        self.assertTrue(a.endswith('а единство — милость,'))
        self.assertTrue(b.startswith('а разделение — наказание».'))
        self.assertIn('Открыто говорить о ней — часть благодарности',b)
        self.assertIn('все сторонники духовного исчезновения полагают',b)
