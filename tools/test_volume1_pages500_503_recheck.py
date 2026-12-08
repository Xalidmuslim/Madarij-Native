"""Preserve conditions and the distinct printed wording of repeated quotations."""
import unittest

from tools.build_reviewed_bilingual import reviewed_corpus


class VolumeOnePages500To503Test(unittest.TestCase):
    def test_conditions_and_author_quote_variants(self):
        d, _ = reviewed_corpus()
        rows = {p["id"]: p for c in d["chapters"] for p in c["paragraphs"]}
        a, b, c = [rows[f"madarij-v1-p{p}-draft"] for p in (501, 502, 503)]
        self.assertIn("если придёшь ко Мне с грехами", a["ru"])
        self.assertIn("Я встречу тебя с прощением", a["ru"])
        self.assertIn("в обоих случаях говорится о тех, кто не покаялся", b["ru"])
        self.assertIn("Если встретишь Меня с грехами", c["ru"])
        self.assertIn("Я приду к тебе с прощением", c["ru"])
        self.assertIn("Ни у того, кто постоянно совершает большой грех, ни у того, кто упорствует в малом", c["ru"])
