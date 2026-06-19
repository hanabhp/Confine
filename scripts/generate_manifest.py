#!/usr/bin/env python
from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

rows = []
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or ".git" in path.parts:
        continue
    rel = path.relative_to(ROOT)
    rows.append({"path": str(rel), "bytes": path.stat().st_size, "sha256": sha256(path)})

(DOCS / "manifest.json").write_text(json.dumps({"generated_at": datetime.utcnow().isoformat() + "Z", "files": rows}, indent=2))
with open(DOCS / "SHA256SUMS.txt", "w") as f:
    for r in rows:
        f.write(f"{r['sha256']}  {r['path']}\n")
print("Wrote docs/manifest.json and docs/SHA256SUMS.txt")
