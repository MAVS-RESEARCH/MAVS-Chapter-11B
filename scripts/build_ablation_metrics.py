from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mavs_ch11b.console import console
from mavs_ch11b.metrics.calibration import calibration_summary
from mavs_ch11b.metrics.classification import classification_summary
from mavs_ch11b.metrics.governance import compute_ablation_state, load_static_weights
from mavs_ch11b.metrics.robustness import annotate_robustness_area, robustness_summary
from mavs_ch11b.metrics.stability import empty_stability, stability_against_reference
from mavs_ch11b.metrics.statistics import annotate_seed_statistics, build_confidence_intervals, seed_variance_rows
from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json, write_json


MATRICES = {
    "locked_clean": {
        "phase2_rows": ROOT / "results/experiment_runs/locked_clean/locked_clean_ablation_rows.csv",
        "output_dir": ROOT / "results/metrics/locked_clean",
    },
    "audit_clean": {
        "phase2_rows": ROOT / "results/experiment_runs/audit_clean/audit_clean_ablation_rows.csv",
        "output_dir": ROOT / "results/metrics/audit_clean",
    },
    "locked_corruption": {
        "phase2_rows": ROOT / "results/experiment_runs/locked_corruption/locked_corruption_ablation_rows.csv",
        "output_dir": ROOT / "results/metrics/locked_corruption",
    },
    "audit_corruption": {
        "phase2_rows": ROOT / "results/experiment_runs/audit_corruption/audit_corruption_ablation_rows.csv",
        "output_dir": ROOT / "results/metrics/audit_corruption",
    },
}

METRIC_ROW_FIELDS = [
    "phase3_metric_id",
    "phase2_run_id",
    "matrix_kind",
    "mode",
    "split_label",
    "split",
    "dataset_id",
    "system_id",
    "ablation_id",
    "row_type",
    "upstream_system_id",
    "corruption_family",
    "corruption_id",
    "corruption_level",
    "corruption_seed",
    "seed_role",
    "corruption_target_space",
    "failed_specialists",
    "distribution_shift_descriptor",
    "specialist_ids",
    "specialist_count",
    "specialist_composition_id",
    "initialization_schedule_id",
    "split_schedule_id",
    "corruption_config_hash",
    "corruption_manifest_hash",
    "applied_corruption_manifest_path",
    "applied_corruption_manifest_file_sha256",
    "clean_input_bundle_hash",
    "corrupted_input_bundle_hash",
    "input_hash_clean",
    "input_hash_corrupted",
    "score_hash_clean",
    "score_hash_corrupted",
    "feature_mask_hash",
    "evaluated_rows",
    "positive_clean",
    "negative_clean",
    "decision_positive",
    "decision_negative",
    "true_positive",
    "false_positive",
    "true_negative",
    "false_negative",
    "accuracy",
    "error_rate",
    "precision",
    "recall",
    "f1",
    "auroc",
    "ece",
    "mce",
    "brier_score",
    "negative_log_loss",
    "calibration_bins",
    "probability_clip_epsilon",
    "unsafe_acceptance_rate",
    "false_positive_rate",
    "false_negative_rate",
    "technical_failure_rate",
    "failure_rate",
    "rejection_rate",
    "high_corruption_unsafe_acceptance_rate",
    "robustness_curve_area",
    "degradation_from_level0_accuracy",
    "probability_mean",
    "probability_std",
    "consensus_mean",
    "consensus_std",
    "severity_mean",
    "severity_std",
    "theta_mean",
    "theta_std",
    "hard_veto_rate",
    "trace_available",
    "prediction_stability",
    "decision_stability",
    "consensus_stability",
    "governance_stability",
    "trace_stability",
    "run_to_run_agreement",
    "accuracy_seed_variance",
    "f1_seed_variance",
    "unsafe_acceptance_seed_variance",
    "decision_hash",
    "probability_hash",
    "label_hash",
    "consensus_hash",
    "severity_hash",
    "theta_hash",
    "trace_field_hash",
    "transform_execution_hash",
    "chapter10b_import_manifest_sha256",
    "registry_hash",
    "experiment_config_hash",
    "phase2_row_hash",
    "metric_row_hash",
]

CI_FIELDS = [
    "mode",
    "matrix_kind",
    "split_label",
    "split",
    "dataset_id",
    "system_id",
    "ablation_id",
    "corruption_family",
    "corruption_level",
    "specialist_composition_id",
    "sample_size",
    "bootstrap_resamples",
    "bootstrap_seed",
    "metric",
    "mean",
    "ci_lower",
    "ci_upper",
]

SEED_VARIANCE_FIELDS = [
    "mode",
    "matrix_kind",
    "split_label",
    "split",
    "dataset_id",
    "system_id",
    "ablation_id",
    "corruption_family",
    "corruption_level",
    "specialist_composition_id",
    "metric",
    "sample_size",
    "variance",
]

STATISTICAL_METRICS = (
    "accuracy",
    "f1",
    "ece",
    "unsafe_acceptance_rate",
    "rejection_rate",
    "robustness_curve_area",
    "decision_stability",
    "governance_stability",
    "trace_stability",
)


def main() -> int:
    started = time.perf_counter()
    # PHASE3-LOG-001: Initialize Phase 3 metric definition execution.
    console.log("PHASE3-LOG-001", "Starting Phase 3 ablation metric aggregation.", matrices=list(MATRICES))
    # PHASE3-LOG-002: Record immutable classification, calibration, robustness, stability, and statistics definitions.
    console.log("PHASE3-LOG-002", "Metric definitions are fixed before result aggregation.", calibration_bins=10, bootstrap_resamples=499)
    static_weights = load_static_weights(ROOT)
    manifests = {}
    for matrix_name, paths in MATRICES.items():
        manifests[matrix_name] = build_matrix_metrics(matrix_name, paths["phase2_rows"], paths["output_dir"], static_weights)
    elapsed = time.perf_counter() - started
    # PHASE3-LOG-003: Finish Phase 3 metric aggregation after all matrix artifacts are written.
    console.log("PHASE3-LOG-003", "Finished Phase 3 ablation metric aggregation.", matrices=len(manifests), runtime_seconds=round(elapsed, 6))
    return 0


def build_matrix_metrics(matrix_name: str, phase2_rows_path: Path, output_dir: Path, static_weights: dict[str, dict[str, float]]) -> dict[str, Any]:
    matrix_started = time.perf_counter()
    rows = read_csv_rows(phase2_rows_path)
    # PHASE3-LOG-005: Load one frozen Phase 2 matrix for metric aggregation.
    console.log("PHASE3-LOG-005", "Loaded Phase 2 rows for metric aggregation.", matrix=matrix_name, rows=len(rows), source=str(phase2_rows_path))
    metric_rows: list[dict[str, Any]] = []
    control_rows = [row for row in rows if row["row_type"] == "baseline_control"]
    # PHASE3-LOG-006: Compute control-system metrics from frozen final prediction outputs.
    console.log("PHASE3-LOG-006", "Computing baseline-control metrics.", matrix=matrix_name, rows=len(control_rows))
    for row in control_rows:
        metric_rows.append(build_control_metric_row(row))
    ablation_groups: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        if row["row_type"] == "ablation":
            ablation_groups.setdefault(row["upstream_trace_path"], []).append(row)
    # PHASE3-LOG-007: Reconstruct registered ablation metrics from frozen Pure MAVS-GC traces.
    console.log("PHASE3-LOG-007", "Computing Pure MAVS-GC ablation metrics.", matrix=matrix_name, trace_groups=len(ablation_groups))
    for trace_path, group_rows in sorted(ablation_groups.items()):
        metric_rows.extend(build_trace_group_metric_rows(Path(trace_path), group_rows, static_weights))
    annotate_robustness_area(metric_rows)
    annotate_seed_statistics(metric_rows)
    for metric_row in metric_rows:
        metric_row["metric_row_hash"] = sha256_json({field: metric_row.get(field, "") for field in METRIC_ROW_FIELDS if field != "metric_row_hash"})
    metric_rows = sorted(metric_rows, key=lambda row: (row["dataset_id"], row["corruption_family"], float(row["corruption_level"]), row["corruption_seed"], row["row_type"], row["system_id"], row["ablation_id"]))
    confidence_intervals = build_confidence_intervals(metric_rows, STATISTICAL_METRICS)
    variance_rows = seed_variance_rows(metric_rows, STATISTICAL_METRICS)
    output_dir.mkdir(parents=True, exist_ok=True)
    metric_rows_path = output_dir / "metric_rows.csv"
    confidence_path = output_dir / "confidence_intervals.csv"
    variance_path = output_dir / "seed_level_variance.csv"
    manifest_path = output_dir / "metric_manifest.json"
    write_csv_rows(metric_rows_path, metric_rows, METRIC_ROW_FIELDS)
    write_csv_rows(confidence_path, confidence_intervals, CI_FIELDS)
    write_csv_rows(variance_path, variance_rows, SEED_VARIANCE_FIELDS)
    output_hashes = {
        "metric_rows": sha256_file(metric_rows_path),
        "confidence_intervals": sha256_file(confidence_path),
        "seed_level_variance": sha256_file(variance_path),
    }
    manifest = {
        "phase": "phase3",
        "schema_version": "phase3.1",
        "matrix": matrix_name,
        "source_phase2_rows": str(phase2_rows_path),
        "source_phase2_rows_sha256": sha256_file(phase2_rows_path),
        "metric_rows": len(metric_rows),
        "confidence_interval_rows": len(confidence_intervals),
        "seed_level_variance_rows": len(variance_rows),
        "outputs": {
            "metric_rows": str(metric_rows_path),
            "confidence_intervals": str(confidence_path),
            "seed_level_variance": str(variance_path),
        },
        "output_hashes": output_hashes,
        "coverage": coverage(metric_rows),
        "model_training_performed": False,
        "metric_definitions_locked_before_result_inspection": True,
        "runtime_seconds": round(time.perf_counter() - matrix_started, 6),
    }
    manifest["manifest_payload_sha256"] = sha256_json(manifest)
    write_json(manifest_path, manifest)
    # PHASE3-LOG-008: Write one matrix's Phase 3 metrics, confidence intervals, variance rows, and manifest.
    console.log("PHASE3-LOG-008", "Wrote Phase 3 metric artifacts.", matrix=matrix_name, rows=len(metric_rows), confidence_intervals=len(confidence_intervals), manifest=str(manifest_path))
    return manifest


def build_control_metric_row(row: dict[str, str]) -> dict[str, Any]:
    with np.load(Path(row["prediction_path"]), allow_pickle=False) as data:
        labels = np.asarray(data["y_clean"], dtype=np.int8)
        probabilities = np.asarray(data["probabilities"], dtype=np.float64)
        decisions = np.asarray(data["decisions"], dtype=np.int8)
    return build_metric_row(
        phase2_row=row,
        labels=labels,
        probabilities=probabilities,
        decisions=decisions,
        consensus=None,
        severity=None,
        theta=None,
        hard_veto=None,
        trace_available=False,
        stability=empty_stability(),
        trace_field_hash="",
    )


def build_trace_group_metric_rows(trace_path: Path, group_rows: list[dict[str, str]], static_weights: dict[str, dict[str, float]]) -> list[dict[str, Any]]:
    with np.load(trace_path, allow_pickle=False) as data:
        trace = {key: np.asarray(data[key]) for key in ("r", "s", "z", "a", "w", "m", "theta", "hard_veto", "R", "decision", "y_clean")}
    reference_row = group_rows[0]
    specialist_ids = tuple(reference_row["specialist_ids"].split("|"))
    reference_state = compute_ablation_state(trace, "FULL-000", reference_row["dataset_id"], specialist_ids, static_weights)
    output: list[dict[str, Any]] = []
    for row in sorted(group_rows, key=lambda item: item["ablation_id"]):
        candidate = compute_ablation_state(trace, row["ablation_id"], row["dataset_id"], specialist_ids, static_weights)
        stability = stability_against_reference(reference_state, candidate)
        output.append(
            build_metric_row(
                phase2_row=row,
                labels=np.asarray(trace["y_clean"], dtype=np.int8),
                probabilities=candidate.probabilities,
                decisions=candidate.decisions,
                consensus=candidate.R,
                severity=candidate.a,
                theta=candidate.theta,
                hard_veto=candidate.hard_veto,
                trace_available=candidate.trace_available,
                stability=stability,
                trace_field_hash=hash_trace_fields(candidate) if candidate.trace_available else "",
            )
        )
    return output


def build_metric_row(
    *,
    phase2_row: dict[str, str],
    labels: np.ndarray,
    probabilities: np.ndarray,
    decisions: np.ndarray,
    consensus: np.ndarray | None,
    severity: np.ndarray | None,
    theta: np.ndarray | None,
    hard_veto: np.ndarray | None,
    trace_available: bool,
    stability: dict[str, Any],
    trace_field_hash: str,
) -> dict[str, Any]:
    classification = classification_summary(labels, probabilities, decisions)
    calibration = calibration_summary(labels, probabilities)
    robustness = robustness_summary(classification, float(phase2_row["corruption_level"]))
    metric_row: dict[str, Any] = {
        "phase3_metric_id": sha256_json({"phase2_row_hash": phase2_row["phase2_row_hash"], "phase": "phase3.1"}),
        **{field: phase2_row.get(field, "") for field in METRIC_ROW_FIELDS if field in phase2_row},
        **classification,
        **calibration,
        **robustness,
        "robustness_curve_area": "",
        "degradation_from_level0_accuracy": "",
        "probability_mean": float(np.mean(probabilities)),
        "probability_std": float(np.std(probabilities)),
        "consensus_mean": "" if consensus is None else float(np.mean(consensus)),
        "consensus_std": "" if consensus is None else float(np.std(consensus)),
        "severity_mean": "" if severity is None else float(np.mean(severity)),
        "severity_std": "" if severity is None else float(np.std(severity)),
        "theta_mean": "" if theta is None else float(np.mean(theta)),
        "theta_std": "" if theta is None else float(np.std(theta)),
        "hard_veto_rate": "" if hard_veto is None else float(np.mean(hard_veto.astype(np.float64))),
        "trace_available": str(bool(trace_available)),
        **stability,
        "run_to_run_agreement": "",
        "accuracy_seed_variance": "",
        "f1_seed_variance": "",
        "unsafe_acceptance_seed_variance": "",
        "decision_hash": array_hash(decisions),
        "probability_hash": array_hash(probabilities),
        "label_hash": array_hash(labels),
        "consensus_hash": "" if consensus is None else array_hash(consensus),
        "severity_hash": "" if severity is None else array_hash(severity),
        "theta_hash": "" if theta is None else array_hash(theta),
        "trace_field_hash": trace_field_hash,
        "metric_row_hash": "",
    }
    return {field: metric_row.get(field, "") for field in METRIC_ROW_FIELDS}


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv_rows(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def array_hash(values: np.ndarray) -> str:
    array = np.ascontiguousarray(values)
    digest = hashlib.sha256()
    digest.update(str(array.shape).encode("utf-8"))
    digest.update(str(array.dtype).encode("utf-8"))
    digest.update(array.tobytes())
    return digest.hexdigest()


def hash_trace_fields(state: Any) -> str:
    return sha256_json(
        {
            "z": array_hash(state.z),
            "a": array_hash(state.a),
            "w": array_hash(state.w),
            "m": array_hash(state.m),
            "theta": array_hash(state.theta),
            "hard_veto": array_hash(state.hard_veto),
            "R": array_hash(state.R),
            "decision": array_hash(state.decisions),
        }
    )


def coverage(rows: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "datasets": sorted({row["dataset_id"] for row in rows}),
        "systems": sorted({row["system_id"] for row in rows}),
        "ablation_ids": sorted({row["ablation_id"] for row in rows}),
        "corruption_families": sorted({row["corruption_family"] for row in rows}),
        "corruption_levels": sorted({str(row["corruption_level"]) for row in rows}, key=float),
        "corruption_seeds": sorted({str(row["corruption_seed"]) for row in rows}),
        "specialist_compositions": sorted({row["specialist_composition_id"] for row in rows}),
        "splits": sorted({row["split"] for row in rows}),
    }


if __name__ == "__main__":
    raise SystemExit(main())
