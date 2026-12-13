import unittest
from tools.build_reviewed_bilingual_volume2 import reviewed_corpus


class Volume2Pages517518ScanTest(unittest.TestCase):
    def test_questions_and_relational_distinction_follow_source(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p517 = pages["madarij-v2-p517-draft"]
        p518 = pages["madarij-v2-p518-draft"]
        self.assertIn("«Могли ли эти мудрые цели осуществиться без этих причин?»", p517)
        self.assertIn("или же вызывают гнев со всех сторон?", p517)
        self.assertIn("а не потому, что оно движение", p518)
        self.assertIn("И всё зло — несправедливость", p518)
        self.assertNotIn("Автор утверждает", p518)
        self.assertNotIn("при справедливом и законном применении", p518)
