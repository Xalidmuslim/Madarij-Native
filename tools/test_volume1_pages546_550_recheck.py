"""Regression for source-confirmed wording on pp. 546–550."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages546To550Test(unittest.TestCase):
    def test_scoped_wording(self):
        corpus, _ = reviewed_corpus()
        text = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        expected = [
            (546, 'лицемеры огорчаются и скорбят.'),
            (546, 'Если же Аллах подвергает людей Книги и Сунны испытанию, очищая их от грехов и искупая их дурные дела, лицемеры довольны и радуются.'),
            (547, 'если только они не покаются.'),
            (547, 'Предания Сунны ускользали от них, и они не берегли их, а оставляли без внимания.'),
            (547, 'В итоге это погубило и то, что они показывали открыто,'),
            (548, 'и то, что скрывали.'),
            (548, 'Аллах сделал его заметным в выражениях их лиц и в случайно сорвавшихся словах.'),
            (548, 'Людям будет дан свет, и каждый будет идти в меру того света, который ему достанется.'),
            (549, 'а на стороне, обращённой к лицемерам, — наказание и возмездие.'),
            (550, 'клянусь Аллахом, неупомянутого больше, чем упомянутого!'),
            (550, 'Они знали и тонкие, и явные проявления лицемерия, знали его в подробностях и в целом. Потому они стали дурно думать о самих себе и боялись оказаться среди лицемеров.'),
        ]
        for page, sentence in expected:
            with self.subTest(page=page, sentence=sentence):
                self.assertIn(sentence, text[f"madarij-v1-p{page}-draft"])


    def test_corrected_words_match_scan_boundaries(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        a, b, c = (rows[f"madarij-v1-p{page}-draft"] for page in (548, 549, 550))
        self.assertIn("رِضْوَانَهُ فَأَحْبَطَ أَعْمَالَهُمْ}", a["ar"])
        self.assertIn("اللَّهُ أَضْغَانَهُمْ (29)", a["ar"].replace("اللَّهُ", "اللَّهُ"))
        self.assertIn("{انْظُرُونَا نَقْتَبِسْ مِنْ نُورِكُمْ}", b["ar"])
        self.assertIn("{أَلَمْ نَكُنْ مَعَكُمْ}", b["ar"])
        self.assertIn("{قَالُوا بَلَى} كانت ظواهركم", b["ar"])
        self.assertIn("{وَلَكِنَّكُمْ فَتَنْتُمْ أَنْفُسَكُمْ", b["ar"].replace("وَلَكِنَّكُمْ", "وَلَكِنَّكُمْ"))
        self.assertTrue(c["ar"].startswith("وَبِئْسَ الْمَصِيرُ (15)}"))
        self.assertIn("Аллах не обнаружит их затаённой неприязни?", a["ru"])
        self.assertIn("Разве мы не были с вами?", b["ru"])
