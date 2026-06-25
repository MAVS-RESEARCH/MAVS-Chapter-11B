"""Calibration metrics for Phase 3 ablation artifacts."""

from __future__ import annotations

from typing import Any

import numpy as np


EPSILON = 1e-12


def calibration_summary(labels: np.ndarray, probabilities: np.ndarray, bins: int = 10) -> dict[str, Any]:
    y_true = np.asarray(labels, dtype=np.float64)
    y_prob = np.clip(np.asarray(probabilities, dtype=np.float64), EPSILON, 1.0 - EPSILON)
    if y_true.shape[0] != y_prob.shape[0]:
        raise ValueError("Labels and probabilities must have equal length.")
    ece = 0.0
    mce = 0.0
    edges = np.linspace(0.0, 1.0, bins + 1)
    for index in range(bins):
        lower = edges[index]
        upper = edges[index + 1]
        if index == bins - 1:
            mask = (y_prob >= lower) & (y_prob <= upper)
        else:
            mask = (y_prob >= lower) & (y_prob < upper)
        if not np.any(mask):
            continue
        bin_confidence = float(np.mean(y_prob[mask]))
        bin_accuracy = float(np.mean(y_true[mask]))
        gap = abs(bin_accuracy - bin_confidence)
        weight = float(np.mean(mask))
        ece += weight * gap
        mce = max(mce, gap)
    brier = float(np.mean((y_prob - y_true) ** 2))
    negative_log_loss = float(-np.mean(y_true * np.log(y_prob) + (1.0 - y_true) * np.log(1.0 - y_prob)))
    return {
        "ece": float(ece),
        "mce": float(mce),
        "brier_score": brier,
        "negative_log_loss": negative_log_loss,
        "calibration_bins": int(bins),
        "probability_clip_epsilon": EPSILON,
    }
