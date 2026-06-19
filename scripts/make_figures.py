#!/usr/bin/env python
from pathlib import Path
from failsafe.figures import plot_prompt_comparison

ROOT = Path(__file__).resolve().parents[1]
plot_prompt_comparison(ROOT / "results/judge_temperament/prompt_version_comparison.csv", ROOT / "figures/prompt_contract_tradeoff.png")
print("Wrote figures/prompt_contract_tradeoff.png")
