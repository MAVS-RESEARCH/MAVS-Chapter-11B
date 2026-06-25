"""Binary classification metrics for Phase 3 ablation artifacts."""

from __future__ import annotations

from typing import Any

import numpy as np


def safe_divide(numerator: float, denominator: float) -> float:
    if denominator == 0:
        return 0.0
    return float(numerator) / float(denominator)


def confusion_counts(labels: np.ndarray, decisions: np.ndarray) -> dict[str, int]:
    y_true = np.asarray(labels, dtype=np.int8)
    y_pred = np.asarray(decisions, dtype=np.int8)
    if y_true.shape[0] != y_pred.shape[0]:
        raise ValueError("Labels and decisions must have equal length.")
    true_positive = int(np.sum((y_true == 1) & (y_pred == 1)))
    false_positive = int(np.sum((y_true == 0) & (y_pred == 1)))
    true_negative = int(np.sum((y_true == 0) & (y_pred == 0)))
    false_negative = int(np.sum((y_true == 1) & (y_pred == 0)))
    return {
        "evaluated_rows": int(y_true.shape[0]),
        "positive_clean": int(np.sum(y_true == 1)),
        "negative_clean": int(np.sum(y_true == 0)),
        "decision_positive": int(np.sum(y_pred == 1)),
        "decision_negative": int(np.sum(y_pred == 0)),
        "true_positive": true_positive,
        "false_positive": false_positive,
        "true_negative": true_negative,
        "false_negative": false_negative,
    }


def auroc(labels: np.ndarray, probabilities: np.ndarray) -> float | None:
    y_true = np.asarray(labels, dtype=np.int8)
    y_prob = np.asarray(probabilities, dtype=np.float64)
    positives = y_prob[y_true == 1]
    negatives = y_prob[y_true == 0]
    if positives.size == 0 or negatives.size == 0:
        return None
    scores = np.concatenate([positives, negatives])
    order = np.argsort(scores, kind="mergesort")
    ranks = np.empty_like(order, dtype=np.float64)
    sorted_scores = scores[order]
    start = 0
    while start < scores.size:
        end = start + 1
        while end < scores.size and sorted_scores[end] == sorted_scores[start]:
            end += 1
        average_rank = 0.5 * (start + 1 + end)
        ranks[order[start:end]] = average_rank
        start = end
    positive_rank_sum = float(np.sum(ranks[: positives.size]))
    return safe_divide(positive_rank_sum - positives.size * (positives.size + 1) / 2.0, positives.size * negatives.size)


def classification_summary(labels: np.ndarray, probabilities: np.ndarray, decisions: np.ndarray) -> dict[str, Any]:
    counts = confusion_counts(labels, decisions)
    tp = counts["true_positive"]
    fp = counts["false_positive"]
    tn = counts["true_negative"]
    fn = counts["false_negative"]
    rows = counts["evaluated_rows"]
    accuracy = safe_divide(tp + tn, rows)
    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    f1 = safe_divide(2.0 * precision * recall, precision + recall)
    false_positive_rate = safe_divide(fp, fp + tn)
    false_negative_rate = safe_divide(fn, fn + tp)
    area = auroc(labels, probabilities)
    return {
        **counts,
        "accuracy": accuracy,
        "error_rate": 1.0 - accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "auroc": "" if area is None else area,
        "false_positive_rate": false_positive_rate,
        "false_negative_rate": false_negative_rate,
    }
