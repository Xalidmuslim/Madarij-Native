"""Guard author-only prose and the direction of necessary implication."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class AuthorOnlyAndImplicationTest(unittest.TestCase):
    def test_scope_and_direction(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        self.assertIn('Ведь следствия качеств имеют место лишь тогда, когда существуют сами качества;',p['madarij-v1-p045-draft'])
        self.assertIn('К последнему относится ильхад сторонников иттихада:',p['madarij-v1-p046-draft'])
        self.assertIn('действие, совершаемое по воле, — необходимое следствие жизни, что слух и зрение — необходимые следствия совершенной жизни',p['madarij-v1-p047-draft'])
        self.assertIn('необходимыми следствиями совершенной жизни',p['madarij-v1-p048-draft'])
