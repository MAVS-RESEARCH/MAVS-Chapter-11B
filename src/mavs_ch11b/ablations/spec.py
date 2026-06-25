"""Typed ablation specifications for Chapter 11B."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any


REQUIRED_ABLATION_FIELDS = {
    "ablation_id",
    "ablation_name",
    "component_removed",
    "mavs_component",
    "hypothesis",
    "expected_accuracy_effect",
    "expected_robustness_effect",
    "expected_calibration_effect",
    "expected_explainability_effect",
    "expected_safety_effect",
    "expected_trace_effect",
    "expected_rejection_tradeoff",
    "allowed_fields_changed",
    "forbidden_fields_changed",
    "upstream_inputs_required",
    "config_hash",
    "registry_hash",
    "locked_manifest_path",
    "exploratory_allowed",
}

IMMUTABLE_FIELDS = {
    "input_features",
    "labels",
    "train_split",
    "test_split",
    "specialist_scores",
    "specialist_checkpoints",
    "corruption_definitions",
    "metric_definitions",
    "random_seeds",
}

GOVERNANCE_FIELDS = {
    "z",
    "a",
    "w",
    "m",
    "theta",
    "hard_veto",
    "trace_persistence",
    "threshold_policy",
    "severity_lambda",
    "mitigation_delta",
    "veto_policy",
    "consensus_policy",
    "matched_random_severity",
    "shuffled_theta",
}


@dataclass(frozen=True)
class AblationSpec:
    ablation_id: str
    ablation_name: str
    component_removed: str
    mavs_component: str
    hypothesis: str
    expected_accuracy_effect: str
    expected_robustness_effect: str
    expected_calibration_effect: str
    expected_explainability_effect: str
    expected_safety_effect: str
    expected_trace_effect: str
    expected_rejection_tradeoff: str
    allowed_fields_changed: list[str]
    forbidden_fields_changed: list[str]
    upstream_inputs_required: list[str]
    config_hash: str
    registry_hash: str
    locked_manifest_path: str
    exploratory_allowed: bool

    @classmethod
    def from_mapping(cls, payload: dict[str, Any]) -> "AblationSpec":
        missing = sorted(REQUIRED_ABLATION_FIELDS - set(payload))
        if missing:
            raise ValueError(f"Ablation spec is missing required fields: {missing}")
        spec = cls(**{field: payload[field] for field in REQUIRED_ABLATION_FIELDS})
        spec.validate()
        return spec

    def validate(self) -> None:
        if not self.ablation_id:
            raise ValueError("Ablation id cannot be empty.")
        unknown_allowed = set(self.allowed_fields_changed) - GOVERNANCE_FIELDS
        if unknown_allowed:
            raise ValueError(f"{self.ablation_id} changes non-governance fields: {sorted(unknown_allowed)}")
        missing_forbidden = IMMUTABLE_FIELDS - set(self.forbidden_fields_changed)
        if missing_forbidden:
            raise ValueError(f"{self.ablation_id} does not forbid immutable fields: {sorted(missing_forbidden)}")
        overlap = set(self.allowed_fields_changed) & set(self.forbidden_fields_changed)
        if overlap:
            raise ValueError(f"{self.ablation_id} both allows and forbids fields: {sorted(overlap)}")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

