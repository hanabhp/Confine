# Result index

## Core Failsafe results

```text
results/failsafe_core/headline_results.json
results/failsafe_core/per_mode_reliability_headlines.csv
```

## Judge-temperament results

```text
results/judge_temperament/prompt_version_comparison.csv
```

Current balanced-112 diagnostic:

```text
v2 strict binary:
agreement 58.04%, recall 23.21%, miss rate 76.79%, FP rate 7.14%, defer 0%

v3 present/absent/uncertain:
agreement 58.93%, recall 41.07%, miss rate 58.93%, FP rate 21.43%, defer 0.89%
```

Interpretation: changing the judge contract changes the measured error profile. The uncertainty-aware contract catches more human-positive failures but increases false positives and almost never uses defer.
