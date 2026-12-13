import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages545546ScanTest(unittest.TestCase):
    def test_story_keeps_reported_scope_and_the_question_of_musa(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p545 = pages["madarij-v2-p545-draft"]
        p546 = pages["madarij-v2-p546-draft"]
        self.assertIn("В одном предании из рассказов сынов Израиля", p545)
        self.assertIn("положил руку себе на голову", p545)
        self.assertIn("Господи, Ты слышишь, что они говорят", p546)
        self.assertIn("Если тот терпит, Аллах избирает его; если доволен, то выделяет его", p546)
        self.assertTrue(pages["madarij-v2-p547-draft"].startswith("Передают также"))

    def test_unverified_change_to_the_musa_report_is_rejected(self):
        target = "batch263_pages545_546.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Господи, Ты слышишь" in r["replace"])
            row["replace"] = row["replace"].replace("Ты слышишь", "Ты не слышишь")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
