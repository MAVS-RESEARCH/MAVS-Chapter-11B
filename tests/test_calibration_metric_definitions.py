import math

import numpy as np

from mavs_ch11b.metrics.calibration import EPSILON, calibration_summary


def test_calibration_metrics_use_fixed_bins_and_clipped_log_loss():
    labels = np.asarray([0, 1, 0, 1], dtype=np.int8)
    probabilities = np.asarray([0.1, 0.9, 0.2, 0.8], dtype=np.float64)
    metrics = calibration_summary(labels, probabilities, bins=2)
    expected_brier = float(np.mean((probabilities - labels) ** 2))
    expected_log_loss = float(-np.mean(labels * np.log(probabilities) + (1 - labels) * np.log(1 - probabilities)))
    assert math.isclose(metrics["brier_score"], expected_brier)
    assert math.isclose(metrics["negative_log_loss"], expected_log_loss)
    assert metrics["mce"] >= metrics["ece"]
    assert metrics["probability_clip_epsilon"] == EPSILON


def test_calibration_clips_extreme_probabilities_without_nan():
    labels = np.asarray([0, 1], dtype=np.int8)
    probabilities = np.asarray([0.0, 1.0], dtype=np.float64)
    metrics = calibration_summary(labels, probabilities)
    assert math.isfinite(metrics["negative_log_loss"])
    assert math.isfinite(metrics["brier_score"])
