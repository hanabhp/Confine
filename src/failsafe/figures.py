from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def plot_prompt_comparison(csv_path: str | Path, out_path: str | Path) -> None:
    """Plot miss and false-positive rates for prompt contracts."""
    df = pd.read_csv(csv_path)
    x = range(len(df))
    width = 0.35
    fig, ax = plt.subplots(figsize=(6.2, 3.2))
    ax.bar([i - width/2 for i in x], df["miss_rate_on_pos_pct"], width, label="miss rate")
    ax.bar([i + width/2 for i in x], df["fp_rate_on_neg_pct"], width, label="FP rate")
    ax.set_xticks(list(x))
    ax.set_xticklabels(["v2 strict", "v3 uncertain"], rotation=0)
    ax.set_ylabel("rate (%)")
    ax.set_xlabel("judge contract")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=200)
    plt.close(fig)
