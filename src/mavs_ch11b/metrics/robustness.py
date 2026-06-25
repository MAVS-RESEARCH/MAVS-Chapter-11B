"""Robustness and safety metrics for Phase 3 ablation artifacts."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

import numpy as np

from mavs_ch11b.metrics.classification import safe_divide


def robustness_summary(counts: dict[str, int], corruption_level: float) -> dict[str, Any]:
    unsafe_acceptance = safe_divide(counts["false_positive"], counts["negative_clean"])
    rejection = safe_divide(counts["decision_negative"], counts["evaluated_rows"])
    failure = safe_divide(counts["false_positive"] + counts["false_negative"], counts["evaluated_rows"])
    return {
        "unsafe_acceptance_rate": unsafe_acceptance,
        "rejection_rate": rejection,
        "technical_failure_rate": 0.0,
        "failure_rate": failure,
        "high_corruption_unsafe_acceptance_rate": unsafe_acceptance if corruption_level >= 0.6 else 0.0,
    }


def annotate_robustness_area(rows: list[dict[str, Any]]) -> None:
    grouped: dict[tuple[str, ...], list[dict[str, Any]]] = defaultdict(list)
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
            str(row["corruption_seed"]),
            str(row["specialist_composition_id"]),
        )
        grouped[key].append(row)
    for members in grouped.values():
        levels = np.asarray([float(member["corruption_level"]) for member in members], dtype=np.float64)
        accuracies = np.asarray([float(member["accuracy"]) for member in members], dtype=np.float64)
        order = np.argsort(levels, kind="mergesort")
        x_values = levels[order]
        y_values = accuracies[order]
        if x_values.size < 2 or float(x_values[-1] - x_values[0]) == 0.0:
            area = float(y_values[0])
        else:
            area = float(np.trapz(y_values, x_values) / (x_values[-1] - x_values[0]))
        for member in members:
            member["robustness_curve_area"] = area
            member["degradation_from_level0_accuracy"] = float(member["accuracy"]) - float(y_values[0])
