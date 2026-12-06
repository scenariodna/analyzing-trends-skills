#!/usr/bin/env python3
"""Maintainers only: rewrite the "files" hashes in release.json after contents are final.

Run: python3 scripts/update_manifest.py
Then run python3 scripts/run_tests.py, which checks the manifest against the files.
"""

from __future__ import annotations

import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    path = ROOT / "release.json"
    rel = json.loads(path.read_text(encoding="utf-8"))
    rel["files"] = {
        str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(ROOT.rglob("*"))
        if p.is_file() and p.name != "release.json" and "__pycache__" not in p.parts
    }
    path.write_text(json.dumps(rel, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"release.json: {len(rel['files'])} files hashed")


if __name__ == "__main__":
    main()
