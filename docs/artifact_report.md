# Failsafe artifact report

## `results/failsafe_core/headline_results.json`

Present. Size: `2189` bytes.

```text
{
  "paper": "Failsafe: Measuring How Reliably Agent Failures Are Detected",
  "source": "User-provided preview PDF and conversation outputs",
  "core_claim": "A reported multi-agent failure rate is an instrument reading whose error should be reported.",
  "headline_results": {
    "per_mode_reliability_range_ac1": "0.76 to 1.00",
    "modes_below_0_85": "judgment-heavy modes with no local check",
    "single_reviewer_miss_confirmed_failures_union": "12%",
    "single_reviewer_miss_majority": "5%",
    "mast_release_audit": "three disjoint 30-trace blocks have byte-for-byte identical label matrices; 30 of 31 identical trajectories get different labels",
    "full_trace_count": 1152,
    "failure_dependence": "co-fire up to 20x chance; per-trace count over-dispersed 3.1x",
    "rate_definition_swing_points": "34 to 45 percentage points",
    "agent_model_fixed_task_rates": "47% versus 85%",
    "capture_recapture_undercount": "1.00x",
    "clustering_interval_widening": "about 1.8x",
    "fault_injection_probe": "step repetition flagged seven times more often than literal repetition occurs",
    "claude_balanced112_v2": {
      "prompt": "v2_strict_binary_balanced112",
      "rows": 112,
```

## `results/failsafe_core/per_mode_reliability_headlines.csv`

Present. Size: `683` bytes.

```text
mode_id,mode_name,paper_status,reported_ac1,reported_single_reviewer_fn
1.1,task constraint compliance / disobey task specification,contested high-prevalence,about 0.83,about 17% for poor task constraint compliance
1.5,unaware of termination / stopping conditions,contested high-prevalence,about 0.81,noted among contested modes
2.2,fail to elicit clarification,near contested / high prevalence,about 0.87,about 10%
3.2,information withholding / incomplete verification depending taxonomy round,contested high-prevalence,about 0.83,about 20%
2.7,ignoring suggestions from agents,lowest AC1 but zero prevalence in MAD headline,about 0.76,excluded from headline prevalence claim
```

## `results/judge_temperament/prompt_version_comparison.csv`

Present. Size: `436` bytes.

```text
prompt,rows,human_pos,human_neg,TP,FN,FP,TN,agreement_pct,recall_on_pos_pct,miss_rate_on_pos_pct,fp_rate_on_neg_pct,precision_pct,defer_rows,defer_rate_pct,mean_latency_ms,p95_latency_ms,mean_failure_score
v2_strict_binary_balanced112,112,56,56,13,43,4,52,58.04,23.21,76.79,7.14,76.47,0,0.0,3173.96,4982.25,0.21
v3_present_absent_uncertain_balanced112,112,56,56,23,33,12,43,58.93,41.07,58.93,21.43,65.71,1,0.89,3696.95,6594.85,0.324
```

