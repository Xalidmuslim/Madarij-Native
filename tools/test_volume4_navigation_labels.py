"""Navigation changes must not affect chapter ranges, prose, or stable IDs."""
import copy
import unittest
from unittest.mock import patch

from tools.build_volume4_assets import build
from tools.volume4_navigation_labels import LABELS
from tools.volume4_source_contents import contents_items, apply_navigation_labels, validate_contents


class Volume4NavigationLabelsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        bundle, structure = build()
        cls.chapters = bundle["chapters"]
        cls.items = structure["groups"][0]["contentsItems"]
        with patch("tools.volume4_source_contents.LABELS", {}):
            cls.original = contents_items(cls.chapters)

    def test_only_title_and_provenance_change(self):
        revised = copy.deepcopy(self.items)
        changed = set()
        for old_item, item in zip(self.original, revised, strict=True):
            for old, topic in zip(old_item["topics"], item["topics"], strict=True):
                key = old["paragraphId"]
                if key in LABELS:
                    self.assertEqual(LABELS[key][1], topic["title"])
                    self.assertEqual("editorial_navigation", topic["provenance"])
                    topic.update(title=old["title"], provenance=old["provenance"])
                    changed.add(key)
        self.assertEqual(changed, set(LABELS))
        self.assertEqual(len(changed), 86)
        self.assertEqual(revised, self.original)
        validate_contents(self.chapters, self.items)

    def test_unknown_cue_fails_closed(self):
        with patch("tools.volume4_source_contents.LABELS",
                   {"v4-p008-02-ru": ("عبارة ليست في هذا الفصل", "Ошибка")}):
            with self.assertRaisesRegex(ValueError, "No matching navigation cue"):
                apply_navigation_labels(self.chapters, copy.deepcopy(self.original))

    def test_existing_named_heading_cannot_be_overwritten(self):
        with self.assertRaisesRegex(ValueError, "override a heading"):
            apply_navigation_labels(self.chapters, copy.deepcopy(self.items))
