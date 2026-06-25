"""Stability metrics for Phase 3 governance ablations."""

from __future__ import annotations

from typing import Any

import numpy as np

from mavs_ch11b.metrics.governance import GovernanceState


def stability_against_reference(reference: GovernanceState, candidate: GovernanceState) -> dict[str, Any]:
    prediction = 1.0 - float(np.mean(np.abs(reference.probabilities - candidate.probabilities)))
    decision = float(np.mean(reference.decisions == candidate.decisions))
    consensus = 1.0 - float(np.mean(np.abs(reference.R - candidate.R)) / 2.0)
    severity = 1.0 - float(np.mean(np.abs(reference.a - candidate.a)))
    theta = 1.0 - float(np.mean(np.abs(reference.theta - candidate.theta)) / 2.0)
    veto = float(np.mean(reference.hard_veto == candidate.hard_veto))
    weights = 1.0 - float(np.mean(np.abs(reference.w - candidate.w)))
    governance = float(np.clip(np.mean([severity, theta, veto, weights]), 0.0, 1.0))
    if not candidate.trace_available:
        trace = 0.0
    else:
        trace = float(np.mean([field_equal(getattr(reference, field), getattr(candidate, field)) for field in ("z", "a", "w", "m", "theta", "hard_veto", "R", "decisions")]))
    return {
        "prediction_stability": float(np.clip(prediction, 0.0, 1.0)),
        "decision_stability": float(np.clip(decision, 0.0, 1.0)),
        "consensus_stability": float(np.clip(consensus, 0.0, 1.0)),
        "governance_stability": governance,
        "trace_stability": trace,
    }


def field_equal(left: np.ndarray, right: np.ndarray) -> float:
    return 1.0 if left.shape == right.shape and np.array_equal(left, right) else 0.0


def empty_stability() -> dict[str, str]:
    return {
        "prediction_stability": "",
        "decision_stability": "",
        "consensus_stability": "",
        "governance_stability": "",
        "trace_stability": "",
    }
