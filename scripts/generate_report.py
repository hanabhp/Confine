#!/usr/bin/env python
from pathlib import Path
from failsafe.report import generate_artifact_report

out = generate_artifact_report(Path(__file__).resolve().parents[1])
print(f"Wrote {out}")
