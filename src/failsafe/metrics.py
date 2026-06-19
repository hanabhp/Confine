from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable

import numpy as np
import pandas as pd

REVIEWER_COLUMNS = ["a1", "a2", "a3"]


def gwet_ac1_binary(labels: np.ndarray | pd.DataFrame) -> float:
    """Compute Gwet's AC1 for binary labels.

    Parameters
    ----------
    labels:
        Matrix of shape `(n_items, n_raters)` containing 0/1 labels.

    Returns
    -------
    float
        Gwet's AC1. Returns 1.0 for degenerate perfect-agreement cases.
    """
    x = np.asarray(labels, dtype=float)
    if x.ndim != 2:
        raise ValueError("labels must be a 2D matrix")
    n_items, n_raters = x.shape
    if n_items == 0 or n_raters < 2:
        return float("nan")

    pair_agreements = []
    for row in x:
        yes = row.sum()
        no = n_raters - yes
        agree_pairs = yes * (yes - 1) / 2 + no * (no - 1) / 2
        total_pairs = n_raters * (n_raters - 1) / 2
        pair_agreements.append(agree_pairs / total_pairs)
    observed = float(np.mean(pair_agreements))

    p_yes = float(x.mean())
    p_no = 1.0 - p_yes
    chance = 2.0 * p_yes * p_no
    if abs(1.0 - chance) < 1e-12:
        return 1.0 if observed == 1.0 else 0.0
    return (observed - chance) / (1.0 - chance)


def per_mode_reliability(df: pd.DataFrame) -> pd.DataFrame:
    """Compute per-mode reliability against the reviewer panel majority."""
    rows = []
    for mode_key, g in df.groupby("mode_key", dropna=False):
        labels = g[REVIEWER_COLUMNS].to_numpy()
        majority = (labels.sum(axis=1) >= 2).astype(int)
        single = labels.reshape(-1)
        ref = np.repeat(majority, labels.shape[1])

        fn = int(((ref == 1) & (single == 0)).sum())
        fp = int(((ref == 0) & (single == 1)).sum())
        pos = int((ref == 1).sum())
        neg = int((ref == 0).sum())

        mode_id = str(g["mode_id"].iloc[0]) if "mode_id" in g else str(g["mode"].iloc[0])
        rows.append({
            "mode_id": mode_id,
            "mode_key": mode_key,
            "support": int(len(g)),
            "prevalence_majority": float(majority.mean()),
            "ac1": gwet_ac1_binary(labels),
            "false_negative_rate": fn / pos if pos else 0.0,
            "false_positive_rate": fp / neg if neg else 0.0,
            "fn_count": fn,
            "fp_count": fp,
            "positive_panel_labels": pos,
            "negative_panel_labels": neg,
        })
    return pd.DataFrame(rows).sort_values(["ac1", "prevalence_majority"], ascending=[True, False])


def single_reviewer_error(df: pd.DataFrame) -> pd.DataFrame:
    """Estimate each reviewer error rate against the 2-of-3 panel majority."""
    rows = []
    panel = (df[REVIEWER_COLUMNS].sum(axis=1) >= 2).astype(int)
    for reviewer in REVIEWER_COLUMNS:
        y = df[reviewer].astype(int)
        fn = int(((panel == 1) & (y == 0)).sum())
        fp = int(((panel == 0) & (y == 1)).sum())
        pos = int((panel == 1).sum())
        neg = int((panel == 0).sum())
        rows.append({
            "reviewer": reviewer,
            "false_negative_count": fn,
            "false_positive_count": fp,
            "panel_positive_count": pos,
            "panel_negative_count": neg,
            "false_negative_rate": fn / pos if pos else 0.0,
            "false_positive_rate": fp / neg if neg else 0.0,
        })
    return pd.DataFrame(rows)


def confusion_from_predictions(df: pd.DataFrame, truth="human_majority", pred="claude_verdict", defer="claude_defer") -> dict:
    """Compute binary prediction metrics with optional defer."""
    d = df.copy()
    if defer not in d.columns:
        d[defer] = 0
    y = d[truth].astype(int)
    p = d[pred].astype(int)
    z = d[defer].astype(int)
    covered = z == 0

    tp = int(((y == 1) & (p == 1)).sum())
    fn = int(((y == 1) & (p == 0) & covered).sum())
    fp = int(((y == 0) & (p == 1)).sum())
    tn = int(((y == 0) & (p == 0) & covered).sum())
    pos = int((y == 1).sum())
    neg = int((y == 0).sum())
    n = int(len(d))

    return {
        "rows": n,
        "human_pos": pos,
        "human_neg": neg,
        "TP": tp,
        "FN": fn,
        "FP": fp,
        "TN": tn,
        "agreement_pct": round(100 * (tp + tn) / n, 2) if n else 0.0,
        "recall_on_pos_pct": round(100 * tp / pos, 2) if pos else 0.0,
        "miss_rate_on_pos_pct": round(100 * fn / pos, 2) if pos else 0.0,
        "fp_rate_on_neg_pct": round(100 * fp / neg, 2) if neg else 0.0,
        "precision_pct": round(100 * tp / (tp + fp), 2) if (tp + fp) else 0.0,
        "defer_rows": int(z.sum()),
        "defer_rate_pct": round(100 * z.mean(), 2) if n else 0.0,
    }
