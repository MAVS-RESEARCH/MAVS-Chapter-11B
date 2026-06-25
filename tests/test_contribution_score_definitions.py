import csv
import json
import math
from pathlib import Path

from mavs_ch11b.verification.hash_utils import sha256_file


def test_component_contribution_manifest_and_hashes_are_complete():
    manifest = json.loads(Path("results/metrics/contribution/component_contribution_manifest.json").read_text(encoding="utf-8"))
    contribution_path = Path(manifest["outputs"]["component_contribution_scores"])
    audit_delta_path = Path(manifest["outputs"]["audit_confirmation_deltas"])
    assert manifest["component_contribution_rows"] == 48600
    assert manifest["audit_confirmation_delta_rows"] == 4860
    assert sha256_file(contribution_path) == manifest["output_hashes"]["component_contribution_scores"]
    assert sha256_file(audit_delta_path) == manifest["output_hashes"]["audit_confirmation_deltas"]
    assert manifest["model_training_performed"] is False


def test_component_contribution_formulas_match_full_reference_rows():
    metric_rows = load_metric_rows_by_hash()
    with Path("results/metrics/contribution/component_contribution_scores.csv").open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for contribution in rows[:250]:
        full = metric_rows[contribution["full_metric_row_hash"]]
        ablated = metric_rows[contribution["ablated_metric_row_hash"]]
        assert contribution["paired_row_identity_verified"] == "True"
        assert_close(float(contribution["accuracy_contribution"]), float(full["accuracy"]) - float(ablated["accuracy"]))
        assert_close(float(contribution["f1_contribution"]), float(full["f1"]) - float(ablated["f1"]))
        assert_close(float(contribution["calibration_contribution"]), float(ablated["ece"]) - float(full["ece"]))
        assert_close(float(contribution["unsafe_acceptance_contribution"]), float(ablated["unsafe_acceptance_rate"]) - float(full["unsafe_acceptance_rate"]))
        assert_close(float(contribution["rejection_burden"]), float(ablated["rejection_rate"]) - float(full["rejection_rate"]))
        assert_close(float(contribution["robustness_contribution"]), float(full["robustness_curve_area"]) - float(ablated["robustness_curve_area"]))


def load_metric_rows_by_hash() -> dict[str, dict[str, str]]:
    output: dict[str, dict[str, str]] = {}
    for path in (
        Path("results/metrics/locked_clean/metric_rows.csv"),
        Path("results/metrics/audit_clean/metric_rows.csv"),
        Path("results/metrics/locked_corruption/metric_rows.csv"),
        Path("results/metrics/audit_corruption/metric_rows.csv"),
    ):
        with path.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                output[row["metric_row_hash"]] = row
    return output


def assert_close(left: float, right: float) -> None:
    assert math.isclose(left, right, rel_tol=1e-12, abs_tol=1e-12)
