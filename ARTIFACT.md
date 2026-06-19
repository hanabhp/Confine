# Artifact guide

This artifact is designed for paper review and long-term reproducibility.

## Reviewer tasks

A reviewer should be able to:

1. Inspect the derived per-mode reliability headlines.
2. Inspect the single-reviewer and judge-temperament summary tables.
3. Recompute judge-temperament metrics from sanitized CSV tables when row-level outputs are present.
4. Run the artifact validator.
5. Generate a complete Markdown artifact report.
6. Reuse the Python package on a fresh dataset with the same schema.

## What is intentionally excluded

- `.env`
- `.venv`
- provider API keys
- raw provider API logs
- private reviewer notes
- non-public datasets
- raw trace text from provider prompts unless the dataset license explicitly permits redistribution

## API-based experiments

Provider-based judge experiments should be rerun from a private working copy. The public artifact includes aggregate and sanitized derived outputs, not credentials and not raw prompts.
