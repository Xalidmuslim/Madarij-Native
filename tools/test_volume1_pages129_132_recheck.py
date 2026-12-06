"""Check the author's own limits of citation and the neighboring wording."""
import json
import unittest
from tools.build_reviewed_bilingual import SOURCE, reviewed_corpus

class Guidance129132Test(unittest.TestCase):
    def test_printed_quotation_and_discourse(self):
        orig={p['id']:p for c in json.loads(SOURCE.read_bytes())['chapters'] for p in c['paragraphs']}
        c,_=reviewed_corpus()
        p={x['id']:x for ch in c['chapters'] for x in ch['paragraphs']}
        k="madarij-v1-p131-draft"
        self.assertEqual(p[k]['ar'],orig[k]['ar'].replace(
            "{أُمِرُوا إِلَّا لِيَعْبُدُوا اللَّهَ مُخْلِصِينَ لَهُ الدِّينَ حُنَفَاءَ}",
            "{وَمَا أُمِرُوا إِلَّا لِيَعْبُدُوا اللَّهَ مُخْلِصِينَ لَهُ الدِّينَ}",1))
        self.assertIn("«Им было велено лишь поклоняться Аллаху, искренне посвящая Ему религию» [аль-Баййина, 98:5].",p[k]['ru'])
        self.assertIn("предпочитает поступать ради Аллаха, а не ради людей.",p["madarij-v1-p129-draft"]["ru"])
        self.assertIn("В подтверждение они передают как хадис слова, у которых нет основания: «Лучшие дела — самые трудные»",p["madarij-v1-p132-draft"]["ru"])

        self.assertIn("О том, как аль-Фатиха опровергает тех, кто отрицает пророчество",p["madarij-v1-p106-draft"]["ru"])
        self.assertNotIn("отрицающих пророчество и посланничество",p["madarij-v1-p106-draft"]["ru"])
