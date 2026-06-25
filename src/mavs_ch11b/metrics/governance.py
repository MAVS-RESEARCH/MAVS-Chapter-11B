"""Governance-state reconstruction for registered Phase 3 ablations."""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

import numpy as np

from mavs_ch11b.console import console


DIAGNOSTIC_FIELDS = (
    "probability_spread",
    "support_disagreement",
    "low_mean_confidence",
    "vote_disagreement",
    "mean_entropy",
)

SEVERITY_WEIGHTS = {
    "probability_spread": 0.30,
    "support_disagreement": 0.25,
    "low_mean_confidence": 0.25,
    "vote_disagreement": 0.20,
    "mean_entropy": 0.0,
}

THETA0 = 0.0
SEVERITY_LAMBDA = 0.35
MITIGATION_DELTA = 0.0
HARD_VETO_THRESHOLD = 0.92
OUTLIER_PENALTY_STRENGTH = 0.35
MIN_WEIGHT = 0.05
MAX_WEIGHT = 0.90
STATIC_SEVERITY_VALUE = 0.50
SOFT_VETO_PENALTY = 0.25


@dataclass(frozen=True)
class GovernanceState:
    z: np.ndarray
    a: np.ndarray
    w: np.ndarray
    m: np.ndarray
    theta: np.ndarray
    hard_veto: np.ndarray
    R: np.ndarray
    decisions: np.ndarray
    probabilities: np.ndarray
    trace_available: bool


def load_static_weights(repo_root: Path) -> dict[str, dict[str, float]]:
    source_manifest = json.loads((repo_root / "results/ch10b_import/ch10b_import_manifest.json").read_text(encoding="utf-8"))
    ch10b_root = Path(source_manifest["ch10b_root"])
    ch10a_root = ch10b_root.parent / "MAVS-Ch10A"
    manifest_path = ch10a_root / "results/system_fits/phase3_system_fit_manifest.json"
    if not manifest_path.exists():
        return {}
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    weights: dict[str, dict[str, float]] = {}
    for dataset_id, metadata in payload.get("datasets", {}).items():
        static_metadata = metadata.get("static_weight_fit", {})
        weights[dataset_id] = {key: float(value) for key, value in static_metadata.get("weights", {}).items()}
    # PHASE3-LOG-004: Load frozen Chapter 10A static ensemble weights for static-rebalancer ablations.
    console.log("PHASE3-LOG-004", "Loaded frozen static rebalancer weights.", datasets=len(weights), source=str(manifest_path))
    return weights


def trace_to_state(trace: dict[str, np.ndarray]) -> GovernanceState:
    R = np.asarray(trace["R"], dtype=np.float64)
    return GovernanceState(
        z=np.asarray(trace["z"], dtype=np.float64),
        a=np.asarray(trace["a"], dtype=np.float64),
        w=np.asarray(trace["w"], dtype=np.float64),
        m=np.asarray(trace["m"], dtype=np.float64),
        theta=np.asarray(trace["theta"], dtype=np.float64),
        hard_veto=np.asarray(trace["hard_veto"], dtype=bool),
        R=R,
        decisions=np.asarray(trace["decision"], dtype=np.int8),
        probabilities=np.clip((R + 1.0) / 2.0, 0.0, 1.0),
        trace_available=True,
    )


def compute_ablation_state(
    trace: dict[str, np.ndarray],
    ablation_id: str,
    dataset_id: str,
    specialist_ids: tuple[str, ...],
    static_weights: dict[str, dict[str, float]],
) -> GovernanceState:
    original = trace_to_state(trace)
    supports = np.asarray(trace["r"], dtype=np.float64)
    probabilities = np.asarray(trace["s"], dtype=np.float64)
    mitigation = np.array(original.m, copy=True)
    diagnostics = np.array(original.z, copy=True)
    severity_for_weights = np.array(original.a, copy=True)
    severity_for_policy = np.array(original.a, copy=True)
    weights = np.array(original.w, copy=True)
    theta = np.array(original.theta, copy=True)
    hard_veto = np.array(original.hard_veto, copy=True)
    trace_available = True

    if ablation_id == "FULL-000":
        return original
    if ablation_id == "ABL-001":
        diagnostics = np.zeros_like(diagnostics)
        severity_for_weights = np.zeros_like(original.a)
        severity_for_policy = np.zeros_like(original.a)
        weights = governed_weights(supports, severity_for_weights)
        theta = threshold(severity_for_policy, mitigation)
        hard_veto = np.zeros_like(original.hard_veto, dtype=bool)
    elif ablation_id == "ABL-002":
        severity_for_weights = np.zeros_like(original.a)
        severity_for_policy = np.zeros_like(original.a)
        weights = governed_weights(supports, severity_for_weights)
        theta = threshold(severity_for_policy, mitigation)
        hard_veto = np.zeros_like(original.hard_veto, dtype=bool)
    elif ablation_id == "ABL-003":
        severity_for_weights = np.full_like(original.a, STATIC_SEVERITY_VALUE, dtype=np.float64)
        severity_for_policy = np.full_like(original.a, STATIC_SEVERITY_VALUE, dtype=np.float64)
        weights = governed_weights(supports, severity_for_weights)
        theta = threshold(severity_for_policy, mitigation)
        hard_veto = severity_for_policy >= HARD_VETO_THRESHOLD
    elif ablation_id == "ABL-004":
        severity_for_weights = deterministic_roll(original.a)
        severity_for_policy = severity_for_weights
        weights = governed_weights(supports, severity_for_weights)
        theta = threshold(severity_for_policy, mitigation)
        hard_veto = severity_for_policy >= HARD_VETO_THRESHOLD
    elif ablation_id == "ABL-005":
        weights = uniform_weights(supports.shape)
    elif ablation_id == "ABL-006":
        weights = static_rebalancer_weights(dataset_id, specialist_ids, supports.shape, static_weights)
    elif ablation_id == "ABL-007":
        mitigation = np.zeros_like(original.m)
        theta = threshold(severity_for_policy, mitigation)
        hard_veto = severity_for_policy >= HARD_VETO_THRESHOLD
    elif ablation_id == "ABL-008":
        theta = threshold(severity_for_policy, mitigation, lambda_value=0.0)
        hard_veto = severity_for_policy >= HARD_VETO_THRESHOLD
    elif ablation_id == "ABL-009":
        theta = threshold(severity_for_policy, mitigation, delta_value=0.0)
        hard_veto = severity_for_policy >= HARD_VETO_THRESHOLD
    elif ablation_id == "ABL-010":
        theta = np.full_like(original.theta, THETA0, dtype=np.float64)
    elif ablation_id == "ABL-011":
        hard_veto = np.zeros_like(original.hard_veto, dtype=bool)
    elif ablation_id == "ABL-012":
        theta = original.theta + original.hard_veto.astype(np.float64) * SOFT_VETO_PENALTY
        hard_veto = np.zeros_like(original.hard_veto, dtype=bool)
    elif ablation_id == "ABL-013":
        theta = deterministic_roll(original.theta)
        hard_veto = deterministic_roll(original.hard_veto)
    elif ablation_id == "ABL-014":
        trace_available = False
    elif ablation_id == "ABL-015":
        diagnostics = np.zeros_like(diagnostics)
        severity_for_weights = np.zeros_like(original.a)
        severity_for_policy = np.zeros_like(original.a)
        mitigation = np.zeros_like(original.m)
        weights = uniform_weights(supports.shape)
        theta = np.full_like(original.theta, THETA0, dtype=np.float64)
        hard_veto = np.zeros_like(original.hard_veto, dtype=bool)
    else:
        raise ValueError(f"Unsupported ablation id: {ablation_id}")

    if ablation_id in {"ABL-005", "ABL-006", "ABL-010", "ABL-011", "ABL-012", "ABL-013", "ABL-014"}:
        severity_for_policy = np.array(original.a, copy=True)
        severity_for_weights = np.array(original.a, copy=True)
    consensus = np.sum(weights * supports, axis=1)
    decisions = ((consensus >= theta) & (~hard_veto)).astype(np.int8)
    return GovernanceState(
        z=diagnostics,
        a=severity_for_policy,
        w=weights,
        m=mitigation,
        theta=theta,
        hard_veto=hard_veto,
        R=consensus,
        decisions=decisions,
        probabilities=np.clip((consensus + 1.0) / 2.0, 0.0, 1.0),
        trace_available=trace_available,
    )


def compute_diagnostics(probabilities: np.ndarray, supports: np.ndarray) -> np.ndarray:
    probabilities = np.asarray(probabilities, dtype=np.float64)
    supports = np.asarray(supports, dtype=np.float64)
    clipped = np.clip(probabilities, 1e-12, 1.0 - 1e-12)
    mean_probability = np.mean(probabilities, axis=1)
    votes = probabilities >= 0.5
    positive_vote_rate = np.mean(votes, axis=1)
    majority_vote_rate = np.maximum(positive_vote_rate, 1.0 - positive_vote_rate)
    entropy = -(clipped * np.log2(clipped) + (1.0 - clipped) * np.log2(1.0 - clipped))
    return np.column_stack(
        [
            np.max(probabilities, axis=1) - np.min(probabilities, axis=1),
            np.std(supports, axis=1),
            1.0 - np.abs(2.0 * mean_probability - 1.0),
            1.0 - majority_vote_rate,
            np.mean(entropy, axis=1),
        ]
    )


def aggregate_severity(z: np.ndarray) -> np.ndarray:
    weights = np.asarray([SEVERITY_WEIGHTS[field] for field in DIAGNOSTIC_FIELDS], dtype=np.float64)
    return np.maximum(np.asarray(z, dtype=np.float64) @ weights, 0.0)


def governed_weights(supports: np.ndarray, severity: np.ndarray) -> np.ndarray:
    supports = np.asarray(supports, dtype=np.float64)
    severity = np.asarray(severity, dtype=np.float64)
    rows, specialists = supports.shape
    base = np.full((rows, specialists), 1.0 / specialists, dtype=np.float64)
    center = np.mean(supports, axis=1, keepdims=True)
    deviation = np.abs(supports - center)
    adjusted = base * np.maximum(0.0, 1.0 - OUTLIER_PENALTY_STRENGTH * severity.reshape(-1, 1) * deviation)
    clipped = np.clip(adjusted, MIN_WEIGHT, MAX_WEIGHT)
    return clipped / clipped.sum(axis=1, keepdims=True)


def uniform_weights(shape: tuple[int, int]) -> np.ndarray:
    rows, specialists = shape
    return np.full((rows, specialists), 1.0 / specialists, dtype=np.float64)


def static_rebalancer_weights(
    dataset_id: str,
    specialist_ids: tuple[str, ...],
    shape: tuple[int, int],
    static_weights: dict[str, dict[str, float]],
) -> np.ndarray:
    rows, specialists = shape
    dataset_weights = static_weights.get(dataset_id, {})
    vector = np.asarray([float(dataset_weights.get(specialist_id, 0.0)) for specialist_id in specialist_ids], dtype=np.float64)
    if vector.shape[0] != specialists or float(np.sum(vector)) <= 0.0:
        vector = np.full(specialists, 1.0 / specialists, dtype=np.float64)
    else:
        vector = vector / np.sum(vector)
    return np.tile(vector.reshape(1, -1), (rows, 1))


def threshold(
    severity: np.ndarray,
    mitigation: np.ndarray,
    *,
    lambda_value: float = SEVERITY_LAMBDA,
    delta_value: float = MITIGATION_DELTA,
) -> np.ndarray:
    return THETA0 + lambda_value * np.asarray(severity, dtype=np.float64) - delta_value * np.asarray(mitigation, dtype=np.float64)


def deterministic_roll(values: np.ndarray) -> np.ndarray:
    if values.shape[0] < 2:
        return np.array(values, copy=True)
    return np.roll(values, 1, axis=0)
