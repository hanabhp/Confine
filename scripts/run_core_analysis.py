#!/usr/bin/env python
from __future__ import annotations

import argparse
from failsafe.analysis import run_human_reliability

parser = argparse.ArgumentParser()
parser.add_argument("--human", required=True, help="Path to human19_wide.csv")
parser.add_argument("--out", default="results/failsafe_core")
args = parser.parse_args()

summary = run_human_reliability(args.human, args.out)
print(summary)
