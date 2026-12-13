import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from tools.build_reviewed_bilingual_volume2 import MANIFEST_DIR, reviewed_corpus


class Volume2Pages568570ScanTest(unittest.TestCase):
    def test_rights_distinction_and_hadith_boundaries(self):
        corpus, _ = reviewed_corpus()
        pages = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        a,b,c,d=(pages[f"madarij-v2-p{i}-draft"] for i in (568,569,570,571))
        self.assertIn("не было для него обязательным",a)
        self.assertIn("Если же у него просят то, на что имеют право",a)
        self.assertTrue(a.endswith("удовлетворённость тем, что ему определено,"))
        self.assertTrue(b.startswith("и независимость от людей за просьбы к ним."))
        self.assertIn("Пусть же просит их меньше или больше",b)
        self.assertTrue(b.rstrip().endswith("Лучше одному из вас выйти с утра,"))
        self.assertTrue(c.startswith("набрать дров и принести их на спине, подать из этого милостыню"))
        self.assertIn("связку дров и продать её",c)
        self.assertEqual(c.count("и он дал им"),3)
        self.assertTrue(c.endswith("и упомянув"))
        self.assertTrue(d.startswith("милостыню, воздержание"))

    def test_unverified_change_to_printed_hadith_rendering_is_rejected(self):
        target = "batch273_pages568_570.json"
        with TemporaryDirectory() as td:
            out=Path(td)
            for path in MANIFEST_DIR.iterdir():
                if path.name != target:
                    (out/path.name).symlink_to(path.resolve())
            data=json.loads((MANIFEST_DIR/target).read_text())
            row=next(r for r in data["replacements"] if "раскалённых углей" in r["replace"])
            row["replace"]=row["replace"].replace("раскалённых углей","имущества")
            (out/target).write_text(json.dumps(data,ensure_ascii=False))
            with self.assertRaisesRegex(ValueError,"Protected quotation changed"):
                reviewed_corpus(manifest_dir=out)
