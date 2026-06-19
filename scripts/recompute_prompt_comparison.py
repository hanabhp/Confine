#!/usr/bin/env python
from __future__ import annotations

from pathlib import Path
import pandas as pd

from failsafe.metrics import confusion_from_predictions

ROOT = Path(__file__).resolve().parents[1]
paths = [
    ("v2_strict_binary_balanced112", ROOT / "results/judge_temperament/claude_balanced112_v2_sanitized.csv"),
    ("v3_present_absent_uncertain_balanced112", ROOT / "results/judge_temperament/claude_balanced112_v3_sanitized.csv"),
]

rows = []
for name, path in paths:
    if not path.exists():
        continue
    df = pd.read_csv(path)
    row = confusion_from_predictions(df)
    row["prompt"] = name
    rows.append(row)

if not rows:
    print("No sanitized row-level files found. Using aggregate table instead.")
    print((ROOT / "results/judge_temperament/prompt_version_comparison.csv").read_text())
else:
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "results/judge_temperament/prompt_version_comparison_recomputed.csv", index=False)
    print(out.to_string(index=False))
