from __future__ import annotations

from pathlib import Path
import json


def _read_head(path: Path, n=20) -> str:
    lines = path.read_text(errors="ignore").splitlines()
    return "\n".join(lines[:n])


def generate_artifact_report(root: str | Path = ".") -> Path:
    """Generate a Markdown report of the artifact contents."""
    root = Path(root)
    docs = root / "docs"
    docs.mkdir(exist_ok=True)
    out = docs / "artifact_report.md"

    expected = [
        "results/failsafe_core/headline_results.json",
        "results/failsafe_core/per_mode_reliability_headlines.csv",
        "results/judge_temperament/prompt_version_comparison.csv",
    ]

    chunks = ["# Failsafe artifact report\n\n"]
    for rel in expected:
        path = root / rel
        chunks.append(f"## `{rel}`\n\n")
        if path.exists():
            chunks.append(f"Present. Size: `{path.stat().st_size}` bytes.\n\n")
            chunks.append("```text\n")
            chunks.append(_read_head(path))
            chunks.append("\n```\n\n")
        else:
            chunks.append("Missing.\n\n")

    out.write_text("".join(chunks))
    return out
