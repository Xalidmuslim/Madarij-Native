import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages560562ScanTest(unittest.TestCase):
    def test_double_boundary_and_three_explicit_answers(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        p560 = pages["madarij-v2-p560-draft"]
        p561 = pages["madarij-v2-p561-draft"]
        p562 = pages["madarij-v2-p562-draft"]
        self.assertEqual(p560.count("Тот сказал: «Нет»"), 3)
        self.assertTrue(p560.endswith("он обретал бы всё"))
        self.assertTrue(p561.startswith("любимое, к чему он стремится"))
        self.assertTrue(p561.endswith("раба, хотя"))
        self.assertTrue(p562.startswith("их действие порой и скрыто от него"))
        self.assertIn("Аллах обладает великой милостью", p562)
        self.assertIn("Кто соблюдает осторожность во всём", p562)

    def test_unverified_change_to_saads_answer_is_rejected(self):
        target = "batch270_pages560_562.json"
        with TemporaryDirectory() as td:
            out = Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out / path.name).symlink_to(path.resolve())
            data = json.loads((MANIFEST_DIR / target).read_text())
            row = next(r for r in data["replacements"] if "мне дороже моего зрения" in r["replace"])
            row["replace"] = row["replace"].replace("мне дороже моего зрения", "мне менее дорого, чем зрение")
            (out / target).write_text(json.dumps(data, ensure_ascii=False))
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
