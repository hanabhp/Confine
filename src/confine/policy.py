from __future__ import annotations

from typing import Iterable, Mapping


def interval_from_reliability(score: float, modes: Iterable[str], reliability: Mapping[str, dict]) -> tuple[float, float]:
    """Build a conservative verdict interval from mode-specific reliability.

    Reliability entries may contain `p_fn`, `p_fp`, and `ci_half_width`.
    The interval is intentionally simple: it widens the score by the largest
    known error radius among exposed modes.
    """
    radius = 0.0
    for mode in modes:
        r = reliability.get(str(mode), {})
        radius = max(radius, float(r.get("p_fn", 0.0)), float(r.get("p_fp", 0.0)), float(r.get("ci_half_width", 0.0)))
    return max(0.0, score - radius), min(1.0, score + radius)


def baseline_policy(score: float, threshold: float = 0.8) -> str:
    """Naked binary gate."""
    return "escalate" if score >= threshold else "commit"


def confine_policy(score: float, modes: Iterable[str], threshold: float, reliability: Mapping[str, dict]) -> dict:
    """Reliability-aware commit, escalate, or defer decision."""
    lo, hi = interval_from_reliability(score, modes, reliability)
    if lo >= threshold:
        action = "escalate"
    elif hi < threshold:
        action = "commit"
    else:
        action = "defer"
    return {"action": action, "score": score, "lo": lo, "hi": hi, "threshold": threshold}
