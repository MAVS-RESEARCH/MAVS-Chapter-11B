import csv
import json
from pathlib import Path

import numpy as np

from mavs_ch11b.metrics.classification import classification_summary
from mavs_ch11b.verification.hash_utils import sha256_file


METRIC_MANIFESTS = {
    "locked_clean": (Path("results/metrics/locked_clean/metric_manifest.json"), 3600),
    "audit_clean": (Path("results/metrics/audit_clean/metric_manifest.json"), 3600),
    "locked_corruption": (Path("results/metrics/locked_corruption/metric_manifest.json"), 28800),
    "audit_corruption": (Path("results/metrics/audit_corruption/metric_manifest.json"), 28800),
}


def test_classification_metric_definitions_are_binary_and_ranked():
    labels = np.asarray([0, 0, 1, 1], dtype=np.int8)
    probabilities = np.asarray([0.05, 0.20, 0.80, 0.95], dtype=np.float64)
    decisions = np.asarray([0, 0, 1, 1], dtype=np.int8)
    metrics = classification_summary(labels, probabilities, decisions)
    assert metrics["accuracy"] == 1.0
    assert metrics["precision"] == 1.0
    assert metrics["recall"] == 1.0
    assert metrics["f1"] == 1.0
    assert metrics["auroc"] == 1.0


def test_metric_manifests_cover_phase2_matrix_rows_and_hashes():
    for _, (manifest_path, expected_rows) in METRIC_MANIFESTS.items():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        metric_path = Path(manifest["outputs"]["metric_rows"])
        assert manifest["metric_rows"] == expected_rows
        assert count_csv_rows(metric_path) == expected_rows
        assert sha256_file(metric_path) == manifest["output_hashes"]["metric_rows"]
        assert sha256_file(Path(manifest["outputs"]["confidence_intervals"])) == manifest["output_hashes"]["confidence_intervals"]
        assert sha256_file(Path(manifest["outputs"]["seed_level_variance"])) == manifest["output_hashes"]["seed_level_variance"]
        assert manifest["model_training_performed"] is False
        assert set(manifest["coverage"]["datasets"]) == {"adult_income", "bank_marketing", "breast_cancer_wisconsin", "credit_card_fraud"}
        assert "FULL-000" in manifest["coverage"]["ablation_ids"]
        assert "ABL-015" in manifest["coverage"]["ablation_ids"]


def test_metric_rows_contain_required_phase3_metric_columns():
    path = Path("results/metrics/locked_corruption/metric_rows.csv")
    with path.open("r", encoding="utf-8", newline="") as handle:
        row = next(csv.DictReader(handle))
    required = {
        "accuracy",
        "f1",
        "precision",
        "recall",
        "auroc",
        "ece",
        "brier_score",
        "negative_log_loss",
        "unsafe_acceptance_rate",
        "rejection_rate",
        "robustness_curve_area",
        "prediction_stability",
        "decision_stability",
        "consensus_stability",
        "governance_stability",
        "trace_stability",
        "run_to_run_agreement",
    }
    assert required.issubset(row.keys())


def count_csv_rows(path: Path) -> int:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return sum(1 for _ in csv.DictReader(handle))
