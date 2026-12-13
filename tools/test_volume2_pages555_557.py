import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages555557ScanTest(unittest.TestCase):
    def test_third_sign_is_on_557_and_poem_follows_printed_scope(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p555 = pages["madarij-v2-p555-draft"]
        p556 = pages["madarij-v2-p556-draft"]
        p557 = pages["madarij-v2-p557-draft"]
        self.assertIn("Так скорее освободится твоё сердце", p555)
        self.assertTrue(p556.endswith("принимать всё от Него"))
        self.assertTrue(p557.startswith("и относить всё к Нему."))
        self.assertIn("А в выборе всякого другого — укор и злополучие", p557)
        self.assertNotIn("самонадеянный выбор", p557)
        self.assertIn("и в её пользу, и против неё", p557)

    def test_unverified_change_to_printed_poem_is_rejected(self):
        target = "batch268_pages555_557.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "Времена переменчивы" in r["replace"])
            row["replace"] = row["replace"].replace("укор", "низость")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
