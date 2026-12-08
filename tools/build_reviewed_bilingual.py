#!/usr/bin/env python3
"""Reproducibly export the first volume as a complete Arabic/Russian comparison corpus.

No APK build, no deletion of source Arabic, no mutation of canonical assets.
The source corpus and ordered, anchored editorial batches stay in GitHub.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "app/src/main/assets/corpus.json"
MANIFEST_DIR = ROOT / "research/editorial/volume1"
OUTPUT = ROOT / "research/editorial/volume1/working-bilingual-corpus.json"


def reviewed_corpus(source: Path = SOURCE, manifest_dir: Path = MANIFEST_DIR) -> tuple[dict, dict]:
    original_bytes = source.read_bytes()
    original = json.loads(original_bytes)
    # Separate author chapters and paper-range navigation; never invent author chapters.
    section_ids = [c["id"] for c in original["chapters"]]
    paragraphs = {p["id"]: p for c in original["chapters"] for p in c["paragraphs"]}
    if len(paragraphs) != sum(len(c["paragraphs"]) for c in original["chapters"]):
        raise ValueError("Duplicate paragraph IDs in bilingual original")
    author_ids = [pid for pid, p in paragraphs.items() if p.get("role") == "author"]
    next_author = dict(zip(author_ids, author_ids[1:]))
    batches = sorted(manifest_dir.glob("batch[0-9][0-9]_pages*.json"))
    if not batches:
        raise ValueError("No literary editorial batches found")
    report = {"base_source_sha256": hashlib.sha256(original_bytes).hexdigest(),
              "sections": len(section_ids), "paragraphs": len(paragraphs), "batches": []}
    for path in batches:
        data = json.loads(path.read_text(encoding="utf-8"))
        scope = data["scope"]
        first, last = scope["first_section"], scope["last_section"]
        if section_ids[first-1:last] != scope["section_ids"] or last-first+1 != 5:
            raise ValueError(f"Navigation scope differs from approved five sections: {path}")
        allowed = {p["id"] for ch in original["chapters"][first-1:last]
                   for p in ch["paragraphs"]}
        if "reviewed_paragraph_ids" in data and set(data["reviewed_paragraph_ids"]) != allowed:
            raise ValueError(f"Reviewed paragraph manifest incomplete: {path}")
        touched = set()
        for edit in data["replacements"]:
            pid, old, new = edit["paragraphId"], edit["find"], edit["replace"]
            if pid not in allowed or not old or not new:
                raise ValueError(f"Invalid edit ID or empty replacement: {pid}")
            p = paragraphs[pid]
            if p["ru"].count(old) != 1:
                raise ValueError(f"Edit anchor stale or repeated in {pid}: {old[:70]}")
            p["ru"] = p["ru"].replace(old, new, 1)
            if not p["ru"].strip():
                raise ValueError(f"Empty Russian text after edit: {pid}")
            touched.add(pid)
        quotation_edits = data.get("arabic_quote_replacements", [])
        for edit in quotation_edits:
            pid, old, new = edit["paragraphId"], edit["find"], edit["replace"]
            paragraph = paragraphs.get(pid)
            # Only a single quoted passage can be altered; surrounding Arabic stays intact.
            def is_quote(value: str, closing_braces: int = 1) -> bool:
                return (isinstance(value, str) and value.startswith("{")
                        and (value.endswith("}") if closing_braces else True)
                        and value.count("{") == 1 and value.count("}") == closing_braces)

            continuation = edit.get("continuationParagraphId")
            if continuation is None:
                valid_quote = is_quote(old) and is_quote(new)
            else:
                following = paragraphs.get(continuation, {})
                first_line = following.get("ar", "").split("\n", 1)[0]
                valid_quote = (
                    pid in allowed and continuation in allowed and continuation == next_author.get(pid)
                    and (edit["printedPage"] + 1) in following.get("source_pages", [])
                    and is_quote(old, 0) and is_quote(new, 0)
                    and paragraph["ar"].endswith(old)
                    and "}" in first_line and "{" not in first_line.split("}", 1)[0]
                )
            if (pid not in allowed or paragraph.get("role") != "author"
                    or edit["printedPage"] not in paragraph.get("source_pages", [])
                    or not valid_quote
                    or not edit.get("reason") or not edit.get("verificationUrl")):
                raise ValueError(f"Invalid Arabic quotation replacement in {pid}")
            if paragraph["ar"].count(old) != 1:
                raise ValueError(f"Arabic quotation anchor stale or repeated in {pid}")
            paragraph["ar"] = paragraph["ar"].replace(old, new, 1)
        report["batches"].append({"file": path.name, "sections": [first,last],
                                  "replacements": len(data["replacements"]),
                                  "edited_paragraphs": len(touched),
                                  "arabic_quote_replacements": len(quotation_edits),
                                  "reviewed_paragraphs": len(allowed)})
    if any(not p.get("ar", "").strip() and p.get("role") != "editor_note"
           for p in paragraphs.values()):
        raise ValueError("Author Arabic source lost")
    if any(not p["ru"].strip() for p in paragraphs.values()):
        raise ValueError("Russian translation lost")
    return original, report


def build(source: Path = SOURCE, manifest_dir: Path = MANIFEST_DIR, output: Path = OUTPUT):
    if source.resolve() == output.resolve():
        raise ValueError("Source and output must be separate")
    corpus, report = reviewed_corpus(source, manifest_dir)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(corpus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report["output_sha256"] = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=OUTPUT)
    args = parser.parse_args()
    build(output=args.out)
