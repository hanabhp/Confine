from __future__ import annotations

from pathlib import Path

import pandas as pd

from .metrics import confusion_from_predictions


def summarize_prompt_file(path: str | Path, name: str) -> dict:
    """Summarize a sanitized row-level judge-output CSV."""
    df = pd.read_csv(path)
    out = confusion_from_predictions(df)
    out["prompt"] = name
    for col in ["latency_ms", "claude_failure_score"]:
        if col in df.columns:
            out[f"mean_{col}"] = round(float(df[col].mean()), 3)
    return out


def compare_prompt_versions(v2_path: str | Path, v3_path: str | Path, out_path: str | Path) -> pd.DataFrame:
    """Compare strict-binary and uncertainty-aware judge contracts."""
    rows = [
        summarize_prompt_file(v2_path, "v2_strict_binary_balanced112"),
        summarize_prompt_file(v3_path, "v3_present_absent_uncertain_balanced112"),
    ]
    df = pd.DataFrame(rows)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    return df
