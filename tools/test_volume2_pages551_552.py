import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages551552ScanTest(unittest.TestCase):
    def test_israili_attribution_and_both_open_quote_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p551 = pages["madarij-v2-p551-draft"]
        p552 = pages["madarij-v2-p552-draft"]
        self.assertIn("В одном предании из рассказов сынов Израиля", p551)
        self.assertIn("когда Я отнимаю у него дорогое ему", p551)
        self.assertTrue(p551.rstrip().endswith("а кто негодует, тому"))
        self.assertTrue(p552.startswith("Моё негодование до встречи со Мной»."))
        self.assertTrue(p552.endswith("Твоим могуществом над творениями даруй мне жизнь,"))
        self.assertTrue(pages["madarij-v2-p553-draft"].startswith("если жизнь будет"))
        self.assertIn("злословить о том, кто его сделал", p552)

    def test_unverified_change_to_transmitted_answer_is_rejected(self):
        target = "batch266_pages551_552.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "когда Я отнимаю" in r["replace"])
            row["replace"] = row["replace"].replace("не противится Мне", "противится Мне")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
