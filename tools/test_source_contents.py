"""Verify that semantic navigation does not replace stored reader IDs."""
import unittest

from tools.build_volume4_assets import build, validate


class SourceContentsTest(unittest.TestCase):
    def test_real_titles_replace_page_ranges_in_visible_contents(self):
        bundle, structure = build()
        items = structure["groups"][0]["contentsItems"]
        self.assertEqual(28, len(items))
        self.assertEqual(("Радость", "v4-p003-01-ru"), (items[0]["title"], items[0]["entryParagraphId"]))
        self.assertEqual(("Тайна", "v4-p027-01-ru"), (items[1]["title"], items[1]["entryParagraphId"]))
        self.assertEqual("Опьянение", next(i["title"] for i in items if i["entryParagraphId"] == "v4-p229-01-ru"))
        self.assertEqual(23, validate(bundle, structure)["navigation_ranges"])

    def test_ranges_cover_all_reader_records_without_changing_order(self):
        bundle, structure = build()
        contents = structure["groups"][0]["contentsItems"]
        chapters = {c["id"]: c["paragraphs"] for c in bundle["chapters"]}
        covered = []
        closes_paper_range = False
        for item in contents:
            spans = item["readingSpans"]
            closes_paper_range |= len(spans) > 1
            for span in spans:
                covered.extend(p["id"] for p in chapters[span["chapterId"]][span["start"]:span["end"]])
            for topic in item["topics"]:
                self.assertTrue(any(p["id"] == topic["paragraphId"] for p in chapters[topic["chapterId"]]))
                self.assertNotIn("· с.", topic["title"])
        self.assertTrue(closes_paper_range)
        self.assertEqual([p["id"] for records in chapters.values() for p in records], covered)

    def test_wrong_semantic_topic_target_is_rejected(self):
        bundle, structure = build()
        structure["groups"][0]["contentsItems"][0]["topics"][0]["chapterId"] = "no-such-chunk"
        with self.assertRaisesRegex(ValueError, "outside its source chapter"):
            validate(bundle, structure)
