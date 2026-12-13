import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages525526ScanTest(unittest.TestCase):
    def test_distinguishes_contentment_from_sensation_and_moral_judgment(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p525 = pages["madarij-v2-p525-draft"]
        p526 = pages["madarij-v2-p526-draft"]
        self.assertIn("не только человеческой, но и животной природе", p525)
        self.assertIn("во всех отношениях несовместимо с поклонением Аллаху", p525)
        self.assertIn("он доволен и тем и другим", p526)
        self.assertIn("Аллах знает, а вы не знаете» (2:216)", p526)
        self.assertIn("А если они вам неприятны, то, быть может, вам неприятно нечто, в чём Аллах поместит много блага» (4:19)", p526)

    def test_unverified_change_to_excerpt_from_4_19_is_rejected(self):
        target = "batch253_pages525_526.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "(4:19)" in r["replace"])
            row["replace"] = row["replace"].replace("много блага", "много зла")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
