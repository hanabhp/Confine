from __future__ import annotations

from pathlib import Path
import re

BANNED_NAMES = {".env", ".venv", "venv", "env", "__pycache__", ".DS_Store"}
SECRET_PATTERNS = [
    re.compile(r"sk-ant-api[0-9A-Za-z_\-]+"),
    re.compile(r"sk-proj-[0-9A-Za-z_\-]+"),
    re.compile(r"ANTHROPIC_API_KEY\s*="),
    re.compile(r"OPENAI_API_KEY\s*="),
    re.compile(r"AIza[0-9A-Za-z_\-]{20,}"),
]


def scan_for_secrets(root: str | Path) -> list[tuple[str, str]]:
    """Return files that look unsafe for a public artifact."""
    root = Path(root)
    bad = []
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if any(part in BANNED_NAMES for part in rel.parts):
            bad.append((str(rel), "banned path name"))
            continue
        if not path.is_file() or path.stat().st_size > 5_000_000:
            continue
        text = path.read_text(errors="ignore")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                bad.append((str(rel), f"secret pattern matched: {pat.pattern}"))
                break
    return bad
