"""Confirm what receives attention in the author's teaching example."""
import unittest
from tools.build_reviewed_bilingual import reviewed_corpus


class TeachingExample136Test(unittest.TestCase):
    def test_attention_is_directed_to_teaching(self):
        corpus, _ = reviewed_corpus()
        text = next(p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]
                    if p["id"] == "madarij-v1-p136-draft")
        self.assertIn("Когда ищущий знания просит наставления или нужно обучить того, кто не знает, лучше всего сосредоточиться на его обучении и заняться этим.", text)
        self.assertNotIn("лучше всего обратиться к нему", text)
