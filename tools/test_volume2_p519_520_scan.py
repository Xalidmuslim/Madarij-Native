import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages519520ScanTest(unittest.TestCase):
    def test_polarity_and_three_causes(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p519 = pages["madarij-v2-p519-draft"]
        p520 = pages["madarij-v2-p520-draft"]
        self.assertIn("сотворения и воли не прервалась", p519)
        self.assertIn("создание, подготовка и поддержка", p519)
        self.assertIn("«Разбери для меня размер этого стиха»", p520)
        self.assertIn("радость души, отрада для глаз и жизнь сердца", p520)
        self.assertNotIn("автор отвечает", p520)

    def test_same_page_cannot_substitute_an_unverified_poem(self):
        target = "batch250_pages519_520.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "И перейди к тому" in r["replace"])
            row["replace"] = row["replace"].replace("что в твоих силах", "что тебе неизвестно")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
