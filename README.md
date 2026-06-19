# Failsafe Artifact

This repository contains code, derived results, documentation, and validation tools for **Failsafe**, a measurement study of how reliably agent failures are detected and reported.

The core claim is simple: a reported multi-agent failure rate is not only a property of the agent system. It is also a property of the measurement instrument used to detect failures. That instrument includes the taxonomy, the labeler, the prompt or rubric, the trace representation, and the reporting rule.

## What is included

- A reusable Python package under `src/failsafe/` for reliability, agreement, reviewer miss-rate, dependence, and reporting analyses.
- A small `src/confine/` prototype for reliability-aware cascade gating.
- Reproducible scripts under `scripts/`.
- Derived result tables under `results/` and `data/derived/`.
- A full code documentation report under `docs/CODE_DOCUMENTATION.md`.
- A SIGMETRICS experiment plan under `docs/SIGMETRICS_EXPERIMENT_PLAN.md`.
- A validation script that checks for missing files and secret patterns before pushing.

## Headline judge-temperament diagnostic

The balanced 112-cell diagnostic contains all 56 human-positive cells and 56 stratified human-negative cells.

| Prompt contract | Rows | Recall on positives | Miss rate | False-positive rate | Defer rate |
|---|---:|---:|---:|---:|---:|
| strict binary v2 | 112 | 23.21% | 76.79% | 7.14% | 0.00% |
| present/absent/uncertain v3 | 112 | 41.07% | 58.93% | 21.43% | 0.89% |

The result is not that v3 is universally better. The result is that the judge contract changes the error profile. Even when the judge is explicitly allowed to say uncertain, it almost never defers.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

make check
make report
make validate
```

The generated report is written to:

```text
docs/artifact_report.md
```

## Repository layout

```text
src/failsafe/                 core analysis package
src/confine/                  reliability-aware cascade-gating prototype
scripts/                      command-line entry points
data/derived/                 derived public tables
data/source_public/           optional public datasets, only if license permits redistribution
results/failsafe_core/        core result tables
results/judge_temperament/    balanced-112 judge diagnostic
docs/                         documentation and artifact reports
tests/                        unit tests for core metrics
```

## Data policy

This public artifact intentionally does not include secrets, private notes, `.env` files, virtual environments, or raw provider API logs. Raw public datasets should be added only if redistribution is permitted. Otherwise, keep source files out of the repo and follow `DATA.md`.
# Confine
