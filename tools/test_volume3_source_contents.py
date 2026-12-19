import copy
import json
import unittest
from pathlib import Path

from tools.volume3_source_contents import LABELS, contents_items


class Volume3SourceContentsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assets = Path(__file__).resolve().parents[1] / "app/src/main/assets"
        cls.chapters = json.loads((assets / "volume3-draft.json").read_text())["chapters"]
        cls.group = json.loads((assets / "volume3-structure.json").read_text())["groups"][0]

    def test_asset_is_reproducible_without_replacing_reader_records(self):
        items = self.group["contentsItems"]
        self.assertEqual(items, contents_items(self.chapters, self.group["items"]))
        self.assertEqual(len(items), 32)
        covered = [
            p["id"]
            for c, i in zip(self.chapters, items)
            for s in i["readingSpans"]
            for p in c["paragraphs"][s["start"]:s["end"]]
        ]
        self.assertEqual(covered, [p["id"] for c in self.chapters for p in c["paragraphs"]])
        self.assertEqual(items[1]["title"], "Добрый нрав")
        self.assertIn("правдивое сновидение", next(i["title"] for i in items if i["entryParagraphId"] == "v3-p330-01-ru"))

    def test_only_named_subsection_claims_a_source_title(self):
        topics = [t for i in self.group["contentsItems"] for t in i["topics"]]
        titled = [t for t in topics if t["provenance"] == "source_heading"]
        self.assertEqual([(t["paragraphId"], t["title"]) for t in titled],
                         [("v3-p036-03-ru", "Чрезвычайно полезный раздел"),
                          ("v3-p396-01-ru", "Степени любви")])
        navigation = [t for t in topics if t["provenance"] == "editorial_navigation"]
        self.assertEqual({t["paragraphId"] for t in navigation}, set(LABELS) - {"v3-p396-01-ru"})
        self.assertEqual(len(navigation), 93)
        retired = [t for t in topics if t["provenance"] == "untitled_section"]
        self.assertEqual(len(retired), 59)
        self.assertTrue(all(t["title"] == "Подраздел" for t in retired))
        by_id = {t["paragraphId"]: t["title"] for t in navigation}
        self.assertEqual(by_id["v3-p006-01-ru"], "Десять степеней щедрости")
        self.assertEqual(by_id["v3-p016-02-ru"], "Что помогает предпочитать других себе")
        self.assertEqual(by_id["v3-p016-08-ru"], "Предпочесть довольство Аллаха")

    def test_mismatch_with_the_printed_heading_fails_closed(self):
        chapters = copy.deepcopy(self.chapters)
        chapters[0]["paragraphs"][1]["ar"] = "منزلة الحب"
        with self.assertRaisesRegex(ValueError, "Unverified introduction"):
            contents_items(chapters, self.group["items"])

    def test_incorrect_anchor_is_not_silently_named(self):
        chapters = copy.deepcopy(self.chapters)
        ps = chapters[0]["paragraphs"]
        index = next(i for i, p in enumerate(ps) if p["id"] == "v3-p006-01-ru")
        ps[index + 1]["ar"] = "وهو الكلام على الحلم"
        with self.assertRaisesRegex(ValueError, "Navigation cue missing at v3-p006-01-ru"):
            contents_items(chapters, self.group["items"])
