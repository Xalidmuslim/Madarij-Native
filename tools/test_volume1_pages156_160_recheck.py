"""Keep the book's own boundaries for seven Qur'anic excerpts."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class Recheck156160Test(unittest.TestCase):
    def test_author_excerpts_and_updated_translation_notes(self):
        corpus,_=reviewed_corpus()
        pages={p["id"]:p for c in corpus["chapters"] for p in c["paragraphs"]}
        tests=[
            (156, "И рабы Всемилостивого", "{وَعِبَادُ الرَّحْمَنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا}"),
            (156, "И помяни Нашего раба Айюба", "{وَاذْكُرْ عَبْدَنَا أَيُّوبَ}"),
            (156, "Ибрахима, Исхака и Я‘куба", "{وَاذْكُرْ عِبَادَنَا إِبْرَاهِيمَ وَإِسْحَاقَ وَيَعْقُوبَ}"),
            (156, "он вновь и вновь обращался", "{نِعْمَ الْعَبْدُ إِنَّهُ أَوَّابٌ}"),
            (157, "Своему рабу Писание»", "{الْحَمْدُ لِلَّهِ الَّذِي أَنْزَلَ عَلَى عَبْدِهِ الْكِتَابَ}"),
            (158, "кто приобщает сотоварищей» [ан-Нахль, 16:99–100]", "{إِنَّهُ لَيْسَ لَهُ سُلْطَانٌ"),
            (159, "пока к нам не пришло несомненное» [аль-Муддассир, 74:46–47]", "حَتَّى أَتَانَا الْيَقِينُ}"),
        ]
        for n,ru,ar in tests:
            with self.subTest(phrase=ru):
                p=pages[f"madarij-v1-p{n}-draft"]
                self.assertIn(ru,p["ru"])
                self.assertIn(ar,p["ar"])
        for n in (156,157,158,159):
            for i in (1,2):
                p=pages[f"madarij-v1-p{n}-draft-editor-note-{i:02}"]
                self.assertNotRegex(p["ru"],r"не восстановлен|Необходима сверка")
