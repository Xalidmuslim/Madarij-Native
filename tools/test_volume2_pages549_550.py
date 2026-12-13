import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages549550ScanTest(unittest.TestCase):
    def test_evening_and_second_side_of_contrast_are_in_printed_order(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p549 = pages["madarij-v2-p549-draft"]
        p550 = pages["madarij-v2-p550-draft"]
        self.assertIn("встречаю утро и вечер", p549)
        self.assertIn("А кто меньше всех тревожится о мирской жизни", p550)
        self.assertIn("его так же, как милость", p550)
        self.assertIn("Атике, сестре Саида", p550)
        self.assertTrue(pages["madarij-v2-p548-draft"].endswith("И не говорит:"))

    def test_unverified_change_to_evening_is_rejected(self):
        target = "batch265_pages549_550.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "встречаю утро и вечер" in r["replace"])
            row["replace"] = row["replace"].replace("утро и вечер", "только утро")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
