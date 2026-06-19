#!/usr/bin/env python
from pathlib import Path
import sys

from failsafe.validate import scan_for_secrets

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md",
    "ARTIFACT.md",
    "DATA.md",
    "RESULTS.md",
    "REPRODUCIBILITY.md",
    "SECURITY.md",
    "requirements.txt",
    "Makefile",
    "results/judge_temperament/prompt_version_comparison.csv",
    "docs/CODE_DOCUMENTATION.md",
]
missing = [r for r in required if not (ROOT / r).exists()]
bad = scan_for_secrets(ROOT)
if missing:
    print("Missing required files:")
    for r in missing:
        print("  -", r)
if bad:
    print("Unsafe files or secret patterns:")
    for rel, reason in bad:
        print(f"  - {rel}: {reason}")
if missing or bad:
    sys.exit(1)
print("Artifact validation passed.")
