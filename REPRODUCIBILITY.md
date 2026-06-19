# Reproducibility instructions

## 1. Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Validate the artifact

```bash
make validate
```

## 3. Regenerate report and manifest

```bash
make manifest
make report
```

## 4. Recompute prompt comparison from sanitized rows

If sanitized row-level judge outputs are present, run:

```bash
python scripts/recompute_prompt_comparison.py
```

If only the aggregate table is present, inspect:

```text
results/judge_temperament/prompt_version_comparison.csv
```

## 5. Run on full source data

Place public source data in the expected paths from `DATA.md`, then run:

```bash
python scripts/run_core_analysis.py --human data/human19_wide.csv --out results/failsafe_core
```
