from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from mavs_ch11b.verification.hash_utils import sha256_file


MATRIX_OUTPUTS = {
    "locked_clean": Path("results/experiment_runs/locked_clean/locked_clean_manifest.json"),
    "audit_clean": Path("results/experiment_runs/audit_clean/audit_clean_manifest.json"),
    "locked_corruption": Path("results/experiment_runs/locked_corruption/locked_corruption_manifest.json"),
    "audit_corruption": Path("results/experiment_runs/audit_corruption/audit_corruption_manifest.json"),
}

REQUIRED_ABLATIONS = {
    "FULL-000",
    "ABL-001",
    "ABL-002",
    "ABL-003",
    "ABL-004",
    "ABL-005",
    "ABL-006",
    "ABL-007",
    "ABL-008",
    "ABL-009",
    "ABL-010",
    "ABL-011",
    "ABL-012",
    "ABL-013",
    "ABL-014",
    "ABL-015",
}

CONTROL_IDS = {
    "CONTROL-single_model",
    "CONTROL-mean_ensemble",
    "CONTROL-static_weighted_ensemble",
    "CONTROL-veto_mavs",
}

EXPECTED_FAMILIES = {
    "feature_noise",
    "missing_features",
    "random_feature_deletion",
    "label_noise",
    "confidence_distortion",
    "adversarial_confidence_inflation",
    "distribution_shift",
    "synthetic_sensor_failure",
    "specialist_failure",
}

EXPECTED_LEVELS = {"0.0", "0.05", "0.1", "0.2", "0.4", "0.6", "0.8", "1.0"}


def load_manifest(name: str) -> dict[str, Any]:
    return json.loads(MATRIX_OUTPUTS[name].read_text(encoding="utf-8"))


def load_rows(name: str) -> list[dict[str, str]]:
    manifest = load_manifest(name)
    path = Path(manifest["outputs"]["ablation_rows"])
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def assert_manifest_hashes(manifest: dict[str, Any]) -> None:
    for key, expected in manifest["output_hashes"].items():
        assert sha256_file(Path(manifest["outputs"][key])) == expected

