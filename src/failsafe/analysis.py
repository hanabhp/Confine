from __future__ import annotations

from pathlib import Path

import pandas as pd

from .io import load_human_wide, write_table
from .metrics import per_mode_reliability, single_reviewer_error


def run_human_reliability(human_csv: str | Path, out_dir: str | Path) -> dict:
    """Run the core human-label reliability pipeline."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = load_human_wide(human_csv)
    per_mode = per_mode_reliability(df)
    reviewer = single_reviewer_error(df)

    write_table(per_mode, out_dir / "per_mode_reliability.csv")
    write_table(reviewer, out_dir / "single_reviewer.csv")

    summary = {
        "rows": int(len(df)),
        "modes": int(df["mode_key"].nunique()),
        "mean_ac1": float(per_mode["ac1"].mean()),
        "min_ac1": float(per_mode["ac1"].min()),
        "max_ac1": float(per_mode["ac1"].max()),
        "mean_single_reviewer_false_negative_rate": float(reviewer["false_negative_rate"].mean()),
        "mean_single_reviewer_false_positive_rate": float(reviewer["false_positive_rate"].mean()),
    }

    (out_dir / "summary.json").write_text(__import__("json").dumps(summary, indent=2))
    return summary
