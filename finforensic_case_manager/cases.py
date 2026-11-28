"""Lightweight case file management with evidence hashes."""

from __future__ import annotations

import hashlib
import json

def analyze(rows, threshold=None):
    case = {"case_id": "CASE-LOCAL", "items": [], "evidence": []}
    for i, row in enumerate(rows):
        title = str(row.get("title", row.get("finding", f"item {i}")))
        note = str(row.get("note", ""))
        digest = hashlib.sha256((title + note).encode()).hexdigest()[:16]
        case["items"].append({"index": i, "title": title, "note": note, "hash": digest})
        case["evidence"].append(digest)
    case["summary"] = f"{len(case['items'])} case items"
    return case
