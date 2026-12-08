import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages258261(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        reviewed, _ = reviewed_corpus()
        cls.pages = {p['id']: p for c in reviewed['chapters'] for p in c['paragraphs']}

    def row(self, page):
        return self.pages[f'madarij-v1-p{page}-draft']

    def test_self_reckoning_before_and_after(self):
        ru = self.row(259)['ru']
        self.assertIn('отдаёт должное и освобождается от обязательства перед тем, кому был должен', ru)
        self.assertIn('покаяние лежит между двумя самоотчётами', ru)
        self.assertIn('из второго следует, что покаяние нужно беречь', ru)

    def test_quran_quote_unchanged_across_spread(self):
        self.assertTrue(self.row(259)['ru'].endswith('«Верующие! Бойтесь Аллаха, и пусть'))
        self.assertTrue(self.row(260)['ru'].startswith('каждая душа посмотрит, что приготовила на завтра»'))
        self.assertIn('для встречи с Аллахом или нет?', self.row(260)['ru'])

    def test_preserved_author_alternatives_and_conditions(self):
        ru = self.row(261)['ru']
        self.assertIn('либо Его прощение и милость, либо гибель и погибель', ru)
        self.assertIn('она никогда бы не очистилась. Если бы Он не повёл её верным путём', ru)
        self.assertIn('«Признаю Твою милость ко мне и признаю свой грех»', ru)
