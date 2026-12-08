"""Reconcile the cross-page quotation and the Arabic proverb with the printed text."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class CrossPageQuotation047058Test(unittest.TestCase):
    def test_drop_no_printed_quotation_words(self):
        corpus,_=reviewed_corpus()
        pages={p['id']:p['ru'] for c in corpus['chapters'] for p in c['paragraphs']}
        self.assertTrue(pages["madarij-v1-p046-draft"].endswith("«Он именуется"))
        self.assertTrue(pages["madarij-v1-p047-draft"].startswith("Возвышенным под всяким именем"))
        self.assertIn("Арабы говорят: «Когда круг собравшихся становится большим, это либо воззвание, либо сокровенная беседа».",pages["madarij-v1-p058-draft"])
        self.assertIn("«Нида» означает воззвание издали, а «ниджа» — сокровенную беседу вблизи.",pages["madarij-v1-p058-draft"])
