from __future__ import annotations

from pathlib import Path
from typing import Iterable

import pandas as pd

REVIEWER_COLUMNS = ["a1", "a2", "a3"]


def load_human_wide(path: str | Path) -> pd.DataFrame:
    """Load the human-labeled wide table.

    Expected schema includes `trace`, `system`, `benchmark`, `round`, `mode`,
    `mode_name`, and reviewer columns `a1`, `a2`, `a3`.
    """
    df = pd.read_csv(path)
    return normalize_human_wide(df)


def normalize_human_wide(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and normalize the human-labeled table."""
    required = {"trace", "system", "benchmark", "round", "mode", "mode_name", *REVIEWER_COLUMNS}
    missing = sorted(required - set(df.columns))
    if missing:
        raise ValueError(f"missing required columns: {missing}")

    out = df.copy()
    for col in REVIEWER_COLUMNS:
        out[col] = out[col].astype(int)
        bad = ~out[col].isin([0, 1])
        if bad.any():
            raise ValueError(f"column {col} contains non-binary labels")

    out["mode_id"] = out["mode"].astype(str)
    out["mode_key"] = out["mode_id"] + " | " + out["mode_name"].astype(str)
    out["nyes"] = out[REVIEWER_COLUMNS].sum(axis=1)
    out["majority"] = (out["nyes"] >= 2).astype(int)
    out["any"] = (out["nyes"] >= 1).astype(int)
    return out


def write_table(df: pd.DataFrame, path: str | Path) -> None:
    """Write a CSV table and create parent directories."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
