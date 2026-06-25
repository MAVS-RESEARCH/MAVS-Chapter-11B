from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mavs_ch11b.console import console
from mavs_ch11b.metrics.contribution import build_audit_confirmation_deltas, build_component_contributions
from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json, write_json


METRIC_INPUTS = [
    ROOT / "results/metrics/locked_clean/metric_rows.csv",
    ROOT / "results/metrics/audit_clean/metric_rows.csv",
    ROOT / "results/metrics/locked_corruption/metric_rows.csv",
    ROOT / "results/metrics/audit_corruption/metric_rows.csv",
]

CONTRIBUTION_FIELDS = [
    "mode",
    "matrix_kind",
    "split_label",
    "split",
    "dataset_id",
    "system_id",
    "ablation_id",
    "corruption_family",
    "corruption_id",
    "corruption_level",
    "corruption_seed",
    "seed_role",
    "specialist_composition_id",
    "input_hash_clean",
    "input_hash_corrupted",
    "score_hash_clean",
    "score_hash_corrupted",
    "corruption_manifest_hash",
    "full_metric_row_hash",
    "ablated_metric_row_hash",
    "accuracy_full",
    "accuracy_ablated",
    "accuracy_contribution",
    "f1_contribution",
    "calibration_contribution",
    "unsafe_acceptance_contribution",
    "rejection_burden",
    "prediction_stability_contribution",
    "decision_stability_contribution",
    "consensus_stability_contribution",
    "governance_stability_contribution",
    "trace_stability_contribution",
    "robustness_contribution",
    "stability_per_rejection",
    "corruption_amplification",
    "corruption_amplification_metric",
    "paired_row_identity_verified",
    "component_contribution_hash",
]

AUDIT_DELTA_FIELDS = [
    "matrix_kind",
    "dataset_id",
    "ablation_id",
    "corruption_family",
    "corruption_level",
    "specialist_composition_id",
    "locked_accuracy_contribution_mean",
    "audit_accuracy_contribution_mean",
    "audit_minus_locked",
    "audit_confirmation_status",
]


def main() -> int:
    started = time.perf_counter()
    # PHASE3-LOG-009: Load all Phase 3 metric rows for component contribution scoring.
    console.log("PHASE3-LOG-009", "Loading metric rows for contribution scoring.", inputs=[str(path) for path in METRIC_INPUTS])
    rows: list[dict[str, Any]] = []
    for path in METRIC_INPUTS:
        rows.extend(read_csv_rows(path))
    # PHASE3-LOG-010: Compute paired component contribution scores against FULL-000.
    console.log("PHASE3-LOG-010", "Building paired component contribution scores.", metric_rows=len(rows))
    contribution_rows = build_component_contributions(rows)
    audit_deltas = build_audit_confirmation_deltas(contribution_rows)
    output_dir = ROOT / "results/metrics/contribution"
    output_dir.mkdir(parents=True, exist_ok=True)
    contribution_path = output_dir / "component_contribution_scores.csv"
    audit_delta_path = output_dir / "audit_confirmation_deltas.csv"
    manifest_path = output_dir / "component_contribution_manifest.json"
    write_csv_rows(contribution_path, contribution_rows, CONTRIBUTION_FIELDS)
    write_csv_rows(audit_delta_path, audit_deltas, AUDIT_DELTA_FIELDS)
    manifest = {
        "phase": "phase3",
        "schema_version": "phase3.1",
        "metric_inputs": [str(path) for path in METRIC_INPUTS],
        "metric_input_hashes": {str(path): sha256_file(path) for path in METRIC_INPUTS},
        "component_contribution_rows": len(contribution_rows),
        "audit_confirmation_delta_rows": len(audit_deltas),
        "outputs": {
            "component_contribution_scores": str(contribution_path),
            "audit_confirmation_deltas": str(audit_delta_path),
        },
        "output_hashes": {
            "component_contribution_scores": sha256_file(contribution_path),
            "audit_confirmation_deltas": sha256_file(audit_delta_path),
        },
        "model_training_performed": False,
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }
    manifest["manifest_payload_sha256"] = sha256_json(manifest)
    write_json(manifest_path, manifest)
    # PHASE3-LOG-011: Write component contribution and audit confirmation artifacts.
    console.log("PHASE3-LOG-011", "Wrote component contribution artifacts.", rows=len(contribution_rows), audit_delta_rows=len(audit_deltas), manifest=str(manifest_path))
    return 0


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv_rows(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


if __name__ == "__main__":
    raise SystemExit(main())
