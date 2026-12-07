"""Volume 2 additional literary review tests: no independent religious checking."""
from __future__ import annotations

import copy
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.build_reviewed_bilingual_volume2 import (
    SOURCE, MANIFEST_DIR, reviewed_corpus
)
from tools.render_volume2_editorial import build as render_build


class Volume2LiteraryReviewTest(unittest.TestCase):
    def test_canonical_source_and_arabic_are_unchanged(self):
        raw = SOURCE.read_bytes()
        original = json.loads(raw)
        revised, report = reviewed_corpus()
        self.assertEqual(report["source_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(len(revised["chapters"]), 9)
        self.assertEqual(sum(len(c["paragraphs"]) for c in revised["chapters"]), 676)
        self.assertEqual(len(report["batches"]), 7)
        self.assertEqual(report["reviewed_paragraphs"], 52)
        self.assertEqual(report["replacements"], 99)
        self.assertEqual(report["edited_paragraphs"], 46)
        self.assertEqual(report["batches"][0]["rejected_candidates"], 1)
        self.assertEqual(
            {k: v for k, v in original.items() if k != "chapters"},
            {k: v for k, v in revised.items() if k != "chapters"}
        )
        changed_ids = []
        for i, (a_chapter, b_chapter) in enumerate(zip(
            original["chapters"], revised["chapters"]
        )):
            self.assertEqual(set(a_chapter), set(b_chapter))
            for key in a_chapter:
                if key != "paragraphs":
                    self.assertEqual(a_chapter[key], b_chapter[key])
            for p, q in zip(a_chapter["paragraphs"], b_chapter["paragraphs"]):
                self.assertEqual(
                    {k: v for k, v in p.items() if k != "ru"},
                    {k: v for k, v in q.items() if k != "ru"},
                )
                if p["ru"] != q["ru"]:
                    self.assertIn(i, (0, 1))
                    changed_ids.append(p["id"])
        self.assertEqual(len(changed_ids), 46)
        self.assertEqual(SOURCE.read_bytes(), raw)

    def test_scanned_pages_33_to_35_preserve_distinct_names_and_actions(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('сама жизнь предполагает действие: всякий живой действует', by_id["madarij-v2-p033-draft"])
        self.assertIn('Многопрощающий, Принимающий покаяние, Отпускающий грехи', by_id["madarij-v2-p033-draft"])
        self.assertIn('И имя Долготерпеливый предполагает того, по отношению к кому проявляется Его долготерпение.', by_id["madarij-v2-p033-draft"])
        self.assertIn('Он — Отпускающий грехи и любит отпускать грехи,', by_id["madarij-v2-p033-draft"])
        self.assertIn('любит прощать и любит покаяние.', by_id["madarij-v2-p034-draft"])
        self.assertIn('прощение промахов, снисхождение к оступившимся, отпущение дурных поступков и прощение преступлений', by_id["madarij-v2-p034-draft"])
        self.assertIn('имена Милосердный, Отпускающий грехи и Прощающий — имя Карающий', by_id["madarij-v2-p035-draft"])
        self.assertIn('мольбу с просьбой, обращение с хвалой и обращение через поклонение', by_id["madarij-v2-p035-draft"])
        self.assertTrue(by_id["madarij-v2-p033-draft"].rstrip().endswith("любит отпускать грехи,"))
        self.assertTrue(by_id["madarij-v2-p034-draft"].startswith("любит прощать"))

    def test_scanned_pages_30_to_32_preserve_author_meaning_and_boundary(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('и целей, для достижения которых эти действия служат путями и средствами', by_id["madarij-v2-p030-draft"])
        self.assertIn('Они — свидетели Аллаха в отношении этих групп, те, кому эти группы вверены, и судьи между ними.', by_id["madarij-v2-p030-draft"])
        self.assertIn('и не относятся к тем,', by_id["madarij-v2-p030-draft"])
        self.assertIn('кто разделил своё дело на части.', by_id["madarij-v2-p031-draft"])
        self.assertIn('Каждое такое действие связано с объектом, без которого оно не совершается.', by_id["madarij-v2-p031-draft"])
        self.assertIn('Так судит о Нём тот, кто судит дурно. Кто приписывает Ему это, тот не воздаёт Аллаху должного и не возвеличивает Его, как подобает.', by_id["madarij-v2-p032-draft"])
        self.assertIn('поскольку это означало бы лишить их совершенства и того, что из них следует.', by_id["madarij-v2-p032-draft"])
        self.assertTrue(by_id["madarij-v2-p030-draft"].rstrip().endswith("и не относятся к тем,"))
        self.assertTrue(by_id["madarij-v2-p031-draft"].startswith("кто разделил"))

    def test_scan_pages_27_to_29_restore_comparison_and_distinct_terms(self):
        corpus, _ = reviewed_corpus()
        by_id = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        self.assertIn('Он не лишает этого дара тех, кто его достоин, и не даёт его тем, кто его недостоин.', by_id["madarij-v2-p027-draft"])
        self.assertIn('Так и вы не опережайте Аллаха и Его Посланника: не говорите, пока он не скажет, и не действуйте, пока он не велит.', by_id["madarij-v2-p027-draft"])
        self.assertIn('желают вам прямого пути и блага так же, как вы пожелали веры', by_id["madarij-v2-p028-draft"])
        self.assertIn('вы бы не уверовали, и ваши души не приняли бы веру', by_id["madarij-v2-p028-draft"])
        self.assertIn('убил одних, а других взял в плен.', by_id["madarij-v2-p028-draft"])
        self.assertIn('сводя всё к одной лишь воле, без причины и без мудрости', by_id["madarij-v2-p029-draft"])
        self.assertIn('а неверующие были оставлены без помощи, вследствие чего не уверовали', by_id["madarij-v2-p029-draft"])

    def test_pages_15_to_17_preserve_source_distinctions(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, phrase in ((15, "считающих их тяжкими"), (16, "даёт Своим созданиям узнать о Нём"), (17, "близость и особое достоинство")):
            self.assertIn(phrase, russian[f"madarij-v2-p{page:03d}-draft"])

    def test_pages_18_to_20_keep_authorial_relations(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        for page, phrase in ((18, "Тем самым они заслужили"), (19, "ни он, ни его потомки"), (20, "Аллах открывает ему")):
            self.assertIn(phrase, russian[f"madarij-v2-p{page:03d}-draft"])

    def test_page_23_keeps_question_about_the_other_deity(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        paragraph = russian["madarij-v2-p023-draft"]
        self.assertIn("«Есть ли наряду с Аллахом другое божество, совершившее всё это?»", paragraph)
        self.assertIn("Разве есть наряду с Аллахом другое божество? Нет, это люди, уклоняющиеся от истины»", paragraph)

    def test_page_24_retains_printed_verse_boundary(self):
        corpus, _ = reviewed_corpus()
        russian = {p["id"]: p["ru"] for c in corpus["chapters"] for p in c["paragraphs"]}
        paragraph = russian["madarij-v2-p024-draft"]
        self.assertIn("Аллах — Творец всего“» (сура «Ар-Раад», 13:16)", paragraph)
        self.assertIn("Вот творение Аллаха. Покажите Мне, что сотворили те, кто помимо Него", paragraph)

    def test_invalid_anchor_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads(
                (MANIFEST_DIR / "batch01_pages003_010.json").read_text()
            )
            manifest["replacements"][0]["find"] = "Фраза, отсутствующая в источнике."
            temp = Path(folder)
            (temp / "batch01_pages003_010.json").write_text(
                json.dumps(manifest, ensure_ascii=False), encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "anchor stale or repeated"):
                reviewed_corpus(manifest_dir=temp)

    def test_quoted_text_cannot_be_edited(self):
        with tempfile.TemporaryDirectory() as folder:
            manifest = json.loads(
                (MANIFEST_DIR / "batch01_pages003_010.json").read_text()
            )
            manifest["replacements"].append({
                "paragraphId": "madarij-v2-p005-05",
                "find": "Пречист Тот, Кто создал его для причинения порчи",
                "replace": "Изменённая прямая цитата",
                "reason": "Test only",
            })
            temp = Path(folder)
            (temp / "batch01_pages003_010.json").write_text(
                json.dumps(manifest, ensure_ascii=False), encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Protected quotation changed"):
                reviewed_corpus(manifest_dir=temp)

    def test_russian_comparison_and_bilingual_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            report = render_build(
                output_json=dest / "ru.json",
                output_html=dest / "ru.html",
                bilingual_html=dest / "bilingual.html",
            )
            self.assertEqual(report["totalChapters"], 9)
            self.assertEqual(report["totalParagraphs"], 676)
            self.assertEqual(report["reviewedParagraphs"], 52)
            self.assertEqual(report["corrections"], 99)
            self.assertEqual(report["editedParagraphs"], 46)
            self.assertEqual(len(report["changes"]), 46)
            self.assertEqual(
                len({r["paragraphId"] for r in report["changes"]}), 46
            )
            self.assertIn("наставить кого-либо или ввести его в заблуждение", json.loads(SOURCE.read_text(encoding="utf-8"))["chapters"][1]["paragraphs"][3]["ru"])
            self.assertTrue(all(
                "oldRussian" in r and "newRussian" in r and r["reasons"]
                for r in report["changes"]
            ))
            self.assertTrue(all("ar" not in r for r in report["changes"]))
            russian = (dest / "ru.html").read_text(encoding="utf-8")
            bilingual = (dest / "bilingual.html").read_text(encoding="utf-8")
            self.assertEqual(russian.count('<article>'), 46)
            self.assertEqual(bilingual.count('<article class="bilingual-pair">'), 676)
            self.assertIn('lang="ar"', bilingual)
            self.assertNotIn('lang="ar"', russian)


if __name__ == "__main__":
    unittest.main()
