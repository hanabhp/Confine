# Data guide

## Expected primary files

The full Failsafe pipeline expects the public MAST/MAD files in the working copy:

```text
data/MAD_human_labelled_dataset.json
data/MAD_full_dataset.json
data/human19_wide.csv
```

The artifact zip includes derived result tables and analysis code. It does not require raw source data to inspect the current headline results.

## Optional secondary datasets for SIGMETRICS

The SIGMETRICS version should add multiple public datasets, if licenses permit:

- MAST/MAD human-labeled cells and full released judge set.
- Who&When-style decisive-step and agent-attribution labels.
- Full-observability trace attribution datasets.
- Multi-perspective attribution datasets.
- Fault-injection or counterfactual replay datasets.

## Redistribution rule

Before putting a raw dataset under `data/source_public/`, verify the license. If redistribution is not allowed, do not add the raw file. Add a download URL, citation, checksum, and expected path instead.
