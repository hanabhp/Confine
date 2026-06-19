# SIGMETRICS experiment plan

The HotNets artifact establishes the systems point. The SIGMETRICS paper should turn it into a full measurement program.

## E1. Full human-cell judge temperament

Run strict, lenient, and uncertainty-aware judge contracts on all human-labeled MAST/MAD cells. The balanced 112 diagnostic is enough for HotNets, but the full human subset is the right SIGMETRICS unit.

## E2. Full released-label relabeling

Run the same contracts on the full public release. Report how the measured failure rate moves with judge contract, model, taxonomy mode, and system framework.

## E3. Multi-dataset validation

Add at least two additional public datasets with different annotation structure. Prioritize datasets with decisive-step labels, full trace observability, counterfactual replay, or multi-perspective attribution.

## E4. Dependence-aware intervals

Report failure rates as intervals that include mode co-firing and trace-level clustering. Independent Bernoulli intervals are too narrow when failures co-occur.

## E5. Measurement-instrument ablations

Treat taxonomy, labeler, prompt, and trace observability as experimental factors. The SIGMETRICS story is stronger if the paper shows which part of the instrument drives the rate swing.

## E6. Confine consequence experiment

Convert reliability intervals into routing consequences: commit, escalate, and defer. Report failure leakage, wasted escalation, strong-call rate, defer rate, and p95 latency.
