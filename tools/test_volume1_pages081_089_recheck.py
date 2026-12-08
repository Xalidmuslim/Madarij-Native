"""Preserve Ibn al-Qayyim's scope and a sentence across the page boundary."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class DreamsAndHealingTest(unittest.TestCase):
    def test_exact_local_changes(self):
        c,_=reviewed_corpus()
        p={x['id']:x['ru'] for ch in c['chapters'] for x in ch['paragraphs']}
        for n,s in [[81,"и верующим в возмещение даются сновидения."],[84,"Сновидения, связанные с ними положения и подробности, а также способы их толкования разбираются в отведённых для этого разделах."],[87,"…одно из величайших препятствий на пути к ней. Положение такого человека подобно положению первого: у обоих испорчено намерение."],[88,"как в ней содержится ответ всем приверженцам религиозных нововведений."]]:
            with self.subTest(page=n):
                self.assertIn(s,p[f'madarij-v1-p{n:03}-draft'])
        self.assertTrue(p['madarij-v1-p086-draft'].endswith('тогда как оно…'))
