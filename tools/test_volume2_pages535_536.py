import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages535536ScanTest(unittest.TestCase):
    def test_exact_five_kinds_and_cross_page_two_alternatives(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p535 = pages["madarij-v2-p535-draft"]
        p536 = pages["madarij-v2-p536-draft"]
        self.assertIn("предписанное, запрещённое, дозволенное, болезненные испытания и приятные милости", p535)
        self.assertTrue(p535.endswith("непременно"))
        self.assertTrue(p536.startswith("либо бывает наказанием за грех"))
        self.assertIn("Либо оно бывает причиной милости", p536)
        self.assertIn("«Твоё предрешение обо мне справедливо»", p536)
        self.assertTrue(pages["madarij-v2-p537-draft"].startswith("…становится наказанием"))

    def test_arbitrary_change_of_the_short_hadith_is_protected(self):
        target = "batch258_pages535_536.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Твоё предрешение" in r["replace"])
            row["replace"] = row["replace"].replace("обо мне справедливо", "обо мне несправедливо")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
