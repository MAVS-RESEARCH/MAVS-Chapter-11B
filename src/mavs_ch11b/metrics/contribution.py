"""Component contribution score construction for Phase 3."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from mavs_ch11b.metrics.calibration import EPSILON
from mavs_ch11b.verification.hash_utils import sha256_json


PAIR_KEY_FIELDS = (
    "mode",
    "matrix_kind",
    "split_label",
    "split",
    "dataset_id",
    "corruption_family",
    "corruption_level",
    "corruption_seed",
    "specialist_composition_id",
    "initialization_schedule_id",
    "split_schedule_id",
    "input_hash_clean",
    "input_hash_corrupted",
    "score_hash_clean",
    "score_hash_corrupted",
    "corruption_manifest_hash",
)


def build_component_contributions(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    full_by_key: dict[tuple[str, ...], dict[str, Any]] = {}
    ablated: list[dict[str, Any]] = []
    for row in rows:
        if row["row_type"] != "ablation":
            continue
        key = tuple(str(row[field]) for field in PAIR_KEY_FIELDS)
        if row["ablation_id"] == "FULL-000":
            full_by_key[key] = row
        elif row["ablation_id"].startswith("ABL-"):
            ablated.append(row)
    clean_lookup = clean_contribution_lookup(rows, full_by_key)
    output: list[dict[str, Any]] = []
    for row in ablated:
        key = tuple(str(row[field]) for field in PAIR_KEY_FIELDS)
        full = full_by_key.get(key)
        if full is None:
            continue
        rejection_burden = metric(row, "rejection_rate") - metric(full, "rejection_rate")
        decision_stability_contribution = metric(full, "decision_stability") - metric(row, "decision_stability")
        accuracy_contribution = metric(full, "accuracy") - metric(row, "accuracy")
        clean_key = (
            row["mode"],
            row["dataset_id"],
            row["ablation_id"],
            row["corruption_family"],
            row["corruption_seed"],
            row["specialist_composition_id"],
        )
        clean_accuracy_contribution = clean_lookup.get(clean_key, accuracy_contribution)
        contribution = {
            "mode": row["mode"],
            "matrix_kind": row["matrix_kind"],
            "split_label": row["split_label"],
            "split": row["split"],
            "dataset_id": row["dataset_id"],
            "system_id": row["system_id"],
            "ablation_id": row["ablation_id"],
            "corruption_family": row["corruption_family"],
            "corruption_id": row["corruption_id"],
            "corruption_level": row["corruption_level"],
            "corruption_seed": row["corruption_seed"],
            "seed_role": row["seed_role"],
            "specialist_composition_id": row["specialist_composition_id"],
            "input_hash_clean": row["input_hash_clean"],
            "input_hash_corrupted": row["input_hash_corrupted"],
            "score_hash_clean": row["score_hash_clean"],
            "score_hash_corrupted": row["score_hash_corrupted"],
            "corruption_manifest_hash": row["corruption_manifest_hash"],
            "full_metric_row_hash": full["metric_row_hash"],
            "ablated_metric_row_hash": row["metric_row_hash"],
            "accuracy_full": metric(full, "accuracy"),
            "accuracy_ablated": metric(row, "accuracy"),
            "accuracy_contribution": accuracy_contribution,
            "f1_contribution": metric(full, "f1") - metric(row, "f1"),
            "calibration_contribution": metric(row, "ece") - metric(full, "ece"),
            "unsafe_acceptance_contribution": metric(row, "unsafe_acceptance_rate") - metric(full, "unsafe_acceptance_rate"),
            "rejection_burden": rejection_burden,
            "prediction_stability_contribution": metric(full, "prediction_stability") - metric(row, "prediction_stability"),
            "decision_stability_contribution": decision_stability_contribution,
            "consensus_stability_contribution": metric(full, "consensus_stability") - metric(row, "consensus_stability"),
            "governance_stability_contribution": metric(full, "governance_stability") - metric(row, "governance_stability"),
            "trace_stability_contribution": metric(full, "trace_stability") - metric(row, "trace_stability"),
            "robustness_contribution": metric(full, "robustness_curve_area") - metric(row, "robustness_curve_area"),
            "stability_per_rejection": decision_stability_contribution / max(rejection_burden, EPSILON),
            "corruption_amplification": accuracy_contribution - clean_accuracy_contribution,
            "corruption_amplification_metric": "accuracy_contribution",
            "paired_row_identity_verified": identical_pair(full, row),
        }
        contribution["component_contribution_hash"] = sha256_json(contribution)
        output.append(contribution)
    return sorted(output, key=lambda item: (item["mode"], item["matrix_kind"], item["dataset_id"], item["ablation_id"], item["corruption_family"], float(item["corruption_level"]), item["corruption_seed"]))


def build_audit_confirmation_deltas(contribution_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    groups: dict[tuple[str, ...], dict[str, list[dict[str, Any]]]] = defaultdict(lambda: {"locked": [], "audit": []})
    for row in contribution_rows:
        key = (
            row["matrix_kind"],
            row["dataset_id"],
            row["ablation_id"],
            row["corruption_family"],
            row["corruption_level"],
            row["specialist_composition_id"],
        )
        if row["mode"] in {"locked", "audit"}:
            groups[key][row["mode"]].append(row)
    output: list[dict[str, Any]] = []
    for key, members in sorted(groups.items()):
        if not members["locked"] or not members["audit"]:
            continue
        locked_mean = mean_metric(members["locked"], "accuracy_contribution")
        audit_mean = mean_metric(members["audit"], "accuracy_contribution")
        if locked_mean == 0.0 or audit_mean == 0.0:
            status = "neutral_or_unresolved"
        elif (locked_mean > 0 and audit_mean > 0) or (locked_mean < 0 and audit_mean < 0):
            status = "confirms" if abs(audit_mean) >= 0.5 * abs(locked_mean) else "weakens"
        else:
            status = "contradicts"
        output.append(
            {
                "matrix_kind": key[0],
                "dataset_id": key[1],
                "ablation_id": key[2],
                "corruption_family": key[3],
                "corruption_level": key[4],
                "specialist_composition_id": key[5],
                "locked_accuracy_contribution_mean": locked_mean,
                "audit_accuracy_contribution_mean": audit_mean,
                "audit_minus_locked": audit_mean - locked_mean,
                "audit_confirmation_status": status,
            }
        )
    return output


def clean_contribution_lookup(rows: list[dict[str, Any]], full_by_key: dict[tuple[str, ...], dict[str, Any]]) -> dict[tuple[str, ...], float]:
    lookup: dict[tuple[str, ...], float] = {}
    for row in rows:
        if row["row_type"] != "ablation" or not str(row["ablation_id"]).startswith("ABL-") or float(row["corruption_level"]) != 0.0:
            continue
        key = tuple(str(row[field]) for field in PAIR_KEY_FIELDS)
        full = full_by_key.get(key)
        if full is None:
            continue
        lookup[
            (
                row["mode"],
                row["dataset_id"],
                row["ablation_id"],
                row["corruption_family"],
                row["corruption_seed"],
                row["specialist_composition_id"],
            )
        ] = metric(full, "accuracy") - metric(row, "accuracy")
    return lookup


def identical_pair(full: dict[str, Any], row: dict[str, Any]) -> bool:
    for field in ("input_hash_clean", "input_hash_corrupted", "score_hash_clean", "score_hash_corrupted", "corruption_manifest_hash"):
        if full[field] != row[field]:
            return False
    return True


def metric(row: dict[str, Any], field: str) -> float:
    value = row.get(field, "")
    if value == "":
        return 0.0
    return float(value)


def mean_metric(rows: list[dict[str, Any]], field: str) -> float:
    if not rows:
        return 0.0
    return sum(metric(row, field) for row in rows) / len(rows)
