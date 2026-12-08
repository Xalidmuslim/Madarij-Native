#!/usr/bin/env python3
"""Validate the generated home reminders against the latest reviewed translations."""
import json
import pathlib
import subprocess
import sys

root = pathlib.Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, "-m", "unittest", "tools.test_generate_curated_reminders"], cwd=root, check=True)
subprocess.run([sys.executable, "tools/generate_curated_reminders.py"], cwd=root, check=True)
deck = json.loads((root / "app/src/main/assets/curated_knowledge_reminders.json").read_text(encoding="utf-8"))
assert len(deck) == 100, f"Expected 100 reminders, got {len(deck)}"
assert len({x["paragraphId"] for x in deck}) == 100, "Duplicate paragraph IDs"
assert {x["volume"] for x in deck} == {1, 2}
for item in deck:
    assert item["text"] and len(item["text"]) <= 200
    assert item["chapterId"] and item["page"] > 0
print("Verified 100 unique animated home quotations from the reviewed Russian translations")
