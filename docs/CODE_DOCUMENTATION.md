# Full code documentation

## Package overview

The repository exposes two small packages.

**`failsafe`** contains the measurement code used by the paper. It loads human-labeled trace tables, computes agreement, estimates single-reviewer error against a panel, summarizes mode-level reliability, and generates reports.

**`confine`** contains the reliability-aware cascade-gating prototype. The historical working name was CalGate. The paper-facing name is Confine because it confines a judge verdict to a reliability interval before routing.

## `src/failsafe/io.py`

Purpose: data loading and schema normalization.

Main functions:

`load_human_wide(path)` reads a CSV table with one row per `(trace, system, benchmark, round, mode)` cell and reviewer columns `a1`, `a2`, `a3`.

`normalize_human_wide(df)` checks required columns, coerces reviewer labels to integers, creates `mode_key`, and computes majority labels if absent.

`write_table(df, path)` writes a CSV file and creates parent directories.

Failure modes handled: missing columns, non-binary labels, empty input tables.

## `src/failsafe/metrics.py`

Purpose: reliability and error metrics.

Main functions:

`gwet_ac1_binary(labels)` computes Gwet's AC1 for binary labels with shape `(n_items, n_raters)`. It uses the standard agreement-minus-chance-over-one-minus-chance form and handles degenerate all-agree cases.

`single_reviewer_error(df)` treats the three-reviewer panel as a reference and computes per-reviewer false negative and false positive events against the panel majority.

`per_mode_reliability(df)` groups by `mode_key` and computes support, prevalence, AC1, false-negative rate, and false-positive rate.

`confusion_from_predictions(df, truth, pred, defer)` computes TP, FN, FP, TN, recall, precision, false-positive rate, and defer rate for judge outputs.

## `src/failsafe/analysis.py`

Purpose: end-to-end core analysis.

Main functions:

`run_human_reliability(human_csv, out_dir)` loads the human-labeled table, computes per-mode reliability and single-reviewer error, and writes CSV and JSON outputs.

`run_from_args()` exposes this analysis through `scripts/run_core_analysis.py`.

## `src/failsafe/judge_temperament.py`

Purpose: compare judge contracts.

Main functions:

`summarize_prompt_file(path, name)` summarizes one sanitized row-level judge output table.

`compare_prompt_versions(v2_path, v3_path, out_path)` writes the prompt-version comparison table.

This module supports the SIGMETRICS extension because it treats a prompt or rubric as part of the measurement instrument.

## `src/failsafe/report.py`

Purpose: artifact-level Markdown reports.

Main functions:

`generate_artifact_report(root)` scans expected result tables, prints table heads, and records which artifacts are present.

## `src/failsafe/validate.py`

Purpose: pre-push safety validation.

Main functions:

`scan_for_secrets(root)` searches for common provider key patterns and banned filenames.

`validate_required_files(root)` checks that the repo contains the documentation, result tables, and scripts expected by the artifact.

## `src/confine/policy.py`

Purpose: reliability-aware routing.

Main functions:

`interval_from_reliability(score, modes, reliability)` widens a judge score by mode-specific false-negative, false-positive, and confidence interval fields.

`baseline_policy(score, threshold)` implements a naked binary gate.

`confine_policy(score, modes, threshold, reliability, defer_mode)` returns commit, escalate, or defer using the reliability interval.

## Scripts

`scripts/run_core_analysis.py` runs the main reliability analysis on `human19_wide.csv`.

`scripts/recompute_prompt_comparison.py` recomputes the balanced-112 prompt comparison from sanitized row-level judge tables, when those tables are available.

`scripts/generate_report.py` creates `docs/artifact_report.md`.

`scripts/generate_manifest.py` creates `docs/manifest.json` and `docs/SHA256SUMS.txt`.

`scripts/validate_artifact.py` checks that the repo is safe to push.

## Testing

`tests/test_metrics.py` checks AC1, confusion computation, and Confine policy behavior on small deterministic examples.

## Design note

The code is intentionally boring. It is meant to make the paper's numbers auditable, not to hide them behind a complex framework.
