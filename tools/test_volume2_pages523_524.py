import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages523524ScanTest(unittest.TestCase):
    def test_discussion_keeps_reported_voice_and_two_questions(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p523 = pages["madarij-v2-p523-draft"]
        p524 = pages["madarij-v2-p524-draft"]
        self.assertIn("не повинуюсь Его повелению, то повинуюсь Его воле", p523)
        self.assertTrue(p523.endswith("и Его мудрости?»"))
        self.assertTrue(p524.startswith("Отвечу:"))
        self.assertIn("не может обойтись без Его защиты и охраны даже на миг", p524)
        self.assertIn("Мною он слышит, Мною видит, Мною прилагает силу и Мною ходит", p524)
        self.assertNotIn("Автор рисует", p524)
        self.assertTrue(pages["madarij-v2-p525-draft"].startswith("«…Когда душа"))

    def test_cannot_arbitrarily_change_the_reported_saying(self):
        target = "batch252_pages523_524.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Мною он слышит" in r["replace"])
            row["replace"] = row["replace"].replace("Мною видит", "Мною говорит")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
