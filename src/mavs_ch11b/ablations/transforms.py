"""Governance-only ablation transform boundaries."""

from __future__ import annotations

from copy import deepcopy
from typing import Any, Mapping

from mavs_ch11b.ablations.spec import AblationSpec, IMMUTABLE_FIELDS


def _zero_like(value: Any) -> Any:
    if isinstance(value, list):
        return [_zero_like(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_zero_like(item) for item in value)
    if isinstance(value, (int, float, bool)):
        return 0
    return value


def _uniform_like(weights: Any) -> Any:
    if isinstance(weights, list) and weights:
        if all(isinstance(item, list) for item in weights):
            return [_uniform_like(item) for item in weights]
        value = 1.0 / len(weights)
        return [value for _ in weights]
    return weights


def changed_top_level_fields(before: Mapping[str, Any], after: Mapping[str, Any]) -> set[str]:
    keys = set(before) | set(after)
    return {key for key in keys if before.get(key) != after.get(key)}


def assert_transform_allowed(spec: AblationSpec, before: Mapping[str, Any], after: Mapping[str, Any]) -> None:
    changed = changed_top_level_fields(before, after)
    forbidden_changed = changed & set(spec.forbidden_fields_changed)
    if forbidden_changed:
        raise ValueError(f"{spec.ablation_id} changed forbidden fields: {sorted(forbidden_changed)}")
    disallowed = changed - set(spec.allowed_fields_changed) - {"ablation_id"}
    if disallowed:
        raise ValueError(f"{spec.ablation_id} changed fields not declared in registry: {sorted(disallowed)}")
    immutable_changed = changed & IMMUTABLE_FIELDS
    if immutable_changed:
        raise ValueError(f"{spec.ablation_id} changed immutable fields: {sorted(immutable_changed)}")


def apply_governance_transform(state: Mapping[str, Any], spec: AblationSpec) -> dict[str, Any]:
    transformed = deepcopy(dict(state))
    transformed["ablation_id"] = spec.ablation_id
    if spec.ablation_id == "FULL-000":
        assert_transform_allowed(spec, state, transformed)
        return transformed
    if spec.ablation_id == "ABL-001":
        transformed["z"] = _zero_like(transformed.get("z", []))
        transformed["a"] = 0
    elif spec.ablation_id == "ABL-002":
        transformed["a"] = 0
    elif spec.ablation_id == "ABL-003":
        transformed["a"] = transformed.get("static_severity", 0)
    elif spec.ablation_id == "ABL-004":
        transformed["a"] = transformed.get("matched_random_severity", 0)
    elif spec.ablation_id == "ABL-005":
        transformed["w"] = _uniform_like(transformed.get("w", []))
    elif spec.ablation_id == "ABL-006":
        transformed["w"] = transformed.get("static_weights", transformed.get("w", []))
    elif spec.ablation_id == "ABL-007":
        transformed["m"] = 0
    elif spec.ablation_id == "ABL-008":
        transformed["severity_lambda"] = 0
    elif spec.ablation_id == "ABL-009":
        transformed["mitigation_delta"] = 0
    elif spec.ablation_id == "ABL-010":
        transformed["theta"] = transformed.get("theta_0", transformed.get("theta"))
    elif spec.ablation_id == "ABL-011":
        transformed["hard_veto"] = False
    elif spec.ablation_id == "ABL-012":
        transformed["hard_veto"] = False
        transformed["veto_policy"] = "soft_veto"
    elif spec.ablation_id == "ABL-013":
        transformed["theta"] = transformed.get("shuffled_theta", transformed.get("theta"))
    elif spec.ablation_id == "ABL-014":
        transformed["trace_persistence"] = False
    elif spec.ablation_id == "ABL-015":
        transformed["z"] = _zero_like(transformed.get("z", []))
        transformed["a"] = 0
        transformed["m"] = 0
        transformed["theta"] = transformed.get("theta_0", transformed.get("theta"))
        transformed["hard_veto"] = False
        transformed["threshold_policy"] = "consensus_only"
        transformed["severity_lambda"] = 0
        transformed["mitigation_delta"] = 0
        transformed["veto_policy"] = "disabled"
        transformed["consensus_policy"] = "consensus_only"
    else:
        raise ValueError(f"Unknown ablation id: {spec.ablation_id}")
    assert_transform_allowed(spec, state, transformed)
    return transformed

