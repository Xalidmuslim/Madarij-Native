import unittest
from tools.build_reviewed_bilingual import reviewed_corpus

class VolumeOnePages394399(unittest.TestCase):
    def test_printed_reading_and_distinct_concepts(self):
        corpus, _ = reviewed_corpus()
        rows = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        get = lambda n: rows[f"madarij-v1-p{n}-draft"]
        verse = "{كُلُّ ذَلِكَ كَانَ سَيِّئَةً عِنْدَ رَبِّكَ مَكْرُوهًا}"
        for n in (391, 394):
            self.assertIn(verse,get(n)["ar"])
        self.assertIn("оба происходят по Его воле, но одно Он любит",get(395)["ru"])
        self.assertIn("Который предопределил всё, доволен не всем",get(398)["ru"])
        self.assertIn("предопределение — от предопределённого",get(398)["ru"])
