"""Keep scan-confirmed legal terms, direction of action, and wording of the cited hadith."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class Style504To507(unittest.TestCase):
    def test_confirmed_wording(self):
        corpus, _ = reviewed_corpus()
        texts = {p["id"]: p for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, snippets in {
            504: ["не с помощью Аллаха и не ради Него", "грехами объёмом почти с целую землю", "упорствуя в них и не каясь"],
            505: ["употребление опьяняющего, кража и безосновательное обвинение в прелюбодеянии", "тому, кто любит, и тому, кто совершил великое благодеяние"],
            506: ["ему не довелось проявить такую же стойкость, как Мусе", "не отнёсся к его поступку так же снисходительно"],
            507: ["гул, подобный гулу пчёл", "его дурные дела прощены за его добрые дела"],
        }.items():
            for s in snippets:
                self.assertIn(s, texts[f"madarij-v1-p{page}-draft"]["ru"])
        self.assertIn("التَّسبيح والتَّكبير والتَّحميد يتعاطفن حول العرش", texts["madarij-v1-p507-draft"]["ar"])
