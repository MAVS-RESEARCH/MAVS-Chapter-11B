"""Statistical summaries for Phase 3 metric rows."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

import numpy as np


BOOTSTRAP_SEED = 1103
BOOTSTRAP_RESAMPLES = 499


def annotate_seed_statistics(rows: list[dict[str, Any]]) -> None:
    groups: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        key = (
            str(row["mode"]),
            str(row["matrix_kind"]),
            str(row["split_label"]),
            str(row["split"]),
            str(row["dataset_id"]),
            str(row["system_id"]),
            str(row["ablation_id"]),
            str(row["corruption_family"]),
            str(row["corruption_level"]),
            str(row["specialist_composition_id"]),
        )
        groups[key].append(row)
    for members in groups.values():
        accuracy_values = numeric_values(members, "accuracy")
        f1_values = numeric_values(members, "f1")
        unsafe_values = numeric_values(members, "unsafe_acceptance_rate")
        accuracy_variance = variance(accuracy_values)
        f1_variance = variance(f1_values)
        unsafe_variance = variance(unsafe_values)
        agreement = max(0.0, 1.0 - accuracy_variance)
        for member in members:
            member["accuracy_seed_variance"] = accuracy_variance
            member["f1_seed_variance"] = f1_variance
            member["unsafe_acceptance_seed_variance"] = unsafe_variance
            member["run_to_run_agreement"] = agreement


def build_confidence_intervals(rows: list[dict[str, Any]], metric_fields: tuple[str, ...]) -> list[dict[str, Any]]:
    groups: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        key = (
            str(row["mode"]),
            str(row["matrix_kind"]),
            str(row["split_label"]),
            str(row["split"]),
            str(row["dataset_id"]),
            str(row["system_id"]),
            str(row["ablation_id"]),
            str(row["corruption_family"]),
            str(row["corruption_level"]),
            str(row["specialist_composition_id"]),
        )
        groups[key].append(row)
    interval_rows: list[dict[str, Any]] = []
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    for key, members in sorted(groups.items()):
        if len(members) < 2:
            continue
        base = {
            "mode": key[0],
            "matrix_kind": key[1],
            "split_label": key[2],
            "split": key[3],
            "dataset_id": key[4],
            "system_id": key[5],
            "ablation_id": key[6],
            "corruption_family": key[7],
            "corruption_level": key[8],
            "specialist_composition_id": key[9],
            "sample_size": len(members),
            "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
            "bootstrap_seed": BOOTSTRAP_SEED,
        }
        for metric in metric_fields:
            values = numeric_values(members, metric)
            if values.size < 2:
                continue
            indices = rng.integers(0, values.size, size=(BOOTSTRAP_RESAMPLES, values.size))
            means = np.mean(values[indices], axis=1)
            interval_rows.append(
                {
                    **base,
                    "metric": metric,
                    "mean": float(np.mean(values)),
                    "ci_lower": float(np.quantile(means, 0.025)),
                    "ci_upper": float(np.quantile(means, 0.975)),
                }
            )
    return interval_rows


def seed_variance_rows(rows: list[dict[str, Any]], metric_fields: tuple[str, ...]) -> list[dict[str, Any]]:
    groups: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        key = (
            str(row["mode"]),
            str(row["matrix_kind"]),
            str(row["split_label"]),
            str(row["split"]),
            str(row["dataset_id"]),
            str(row["system_id"]),
            str(row["ablation_id"]),
            str(row["corruption_family"]),
            str(row["corruption_level"]),
            str(row["specialist_composition_id"]),
        )
        groups[key].append(row)
    output: list[dict[str, Any]] = []
    for key, members in sorted(groups.items()):
        for metric in metric_fields:
            values = numeric_values(members, metric)
            if values.size < 2:
                continue
            output.append(
                {
                    "mode": key[0],
                    "matrix_kind": key[1],
                    "split_label": key[2],
                    "split": key[3],
                    "dataset_id": key[4],
                    "system_id": key[5],
                    "ablation_id": key[6],
                    "corruption_family": key[7],
                    "corruption_level": key[8],
                    "specialist_composition_id": key[9],
                    "metric": metric,
                    "sample_size": values.size,
                    "variance": variance(values),
                }
            )
    return output


def numeric_values(rows: list[dict[str, Any]], field: str) -> np.ndarray:
    values = []
    for row in rows:
        value = row.get(field, "")
        if value == "":
            continue
        values.append(float(value))
    return np.asarray(values, dtype=np.float64)


def variance(values: np.ndarray) -> float:
    if values.size < 2:
        return 0.0
    return float(np.var(values, ddof=1))
