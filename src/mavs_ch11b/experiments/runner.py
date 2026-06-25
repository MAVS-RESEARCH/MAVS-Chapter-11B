"""Phase 2 controlled clean and corruption ablation matrix runner."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from mavs_ch11b.adapters.ch10b_runner import read_csv_rows, write_csv_rows
from mavs_ch11b.adapters.ch10b_systems import CH10B_CONTROL_SYSTEMS, CH10B_REFERENCE_SYSTEM
from mavs_ch11b.console import console
from mavs_ch11b.experiments.matrix import coverage_summary, load_experiment_config, load_locked_ablation_specs
from mavs_ch11b.experiments.run_manifest import build_matrix_manifest, write_jsonl, write_matrix_manifest
from mavs_ch11b.experiments.trace_writer import PHASE2_TRACE_INDEX_FIELDS, phase2_trace_schema_hash, row_hash, transform_execution_hash
from mavs_ch11b.verification.hash_utils import sha256_file
from mavs_ch11b.verification.import_audit import read_json


ABLATION_ROW_FIELDS = [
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
    "failed_specialists",
    "distribution_shift_descriptor",
    "specialist_ids",
    "specialist_count",
    "specialist_composition_id",
    "initialization_schedule_id",
    "split_schedule_id",
    "corrupted_rows",
    "prediction_path",
    "prediction_sha256",
    "prediction_payload_hash",
    "prediction_rows",
    "upstream_trace_path",
    "upstream_trace_sha256",
    "upstream_trace_rows",
    "upstream_trace_schema_hash",
    "phase2_trace_schema_hash",
    "trace_required",
    "trace_format",
    "allowed_fields_changed",
    "forbidden_fields_changed",
    "transform_execution_hash",
    "chapter10b_import_manifest_sha256",
    "registry_hash",
    "experiment_config_hash",
    "phase2_row_hash",
]

RUN_MANIFEST_FIELDS = [
    "phase2_run_id",
    "matrix_kind",
    "mode",
    "split_label",
    "split",
    "dataset_id",
    "seed",
    "initialization_schedule_id",
    "split_schedule_id",
    "specialist_composition_id",
    "system_id",
    "ablation_id",
    "corruption_family",
    "corruption_level",
    "chapter10b_import_manifest_sha256",
    "registry_hash",
    "experiment_config_hash",
    "output_hashes",
]


def run_phase2_matrix(config_path: Path, repo_root: Path | None = None) -> dict[str, Any]:
    root = repo_root or Path.cwd()
    config = load_experiment_config(config_path)
    # PHASE2-LOG-005: Start execution of one Phase 2 ablation matrix.
    console.log("PHASE2-LOG-005", "Starting Phase 2 matrix execution.", matrix_id=config["matrix_id"], mode=config["mode"], matrix_kind=config["matrix_kind"])
    import_manifest_path = root / config["chapter10b_import_manifest"]
    import_manifest = read_json(import_manifest_path)
    ch10b_root = Path(import_manifest["ch10b_root"])
    chapter10b_import_hash = sha256_file(import_manifest_path)
    registry_manifest = read_json(root / config["locked_registry_manifest"])
    locked_registry_path = root / registry_manifest["locked_registry_path"]
    specs, registry_hash = load_locked_ablation_specs(locked_registry_path)
    if registry_hash != registry_manifest["registry_hash"]:
        raise ValueError("Locked registry hash does not match registry manifest.")
    prediction_rows = read_csv_rows(ch10b_root / config["source_prediction_index"])
    trace_rows = read_csv_rows(ch10b_root / config["source_trace_index"])
    selected_prediction_rows = _select_rows(prediction_rows, config)
    selected_trace_rows = _select_rows(trace_rows, config)
    # PHASE2-LOG-006: Build baseline-control rows from frozen Chapter 10B prediction outputs.
    console.log("PHASE2-LOG-006", "Building baseline-control rows.", matrix_id=config["matrix_id"], source_rows=len(selected_prediction_rows))
    rows: list[dict[str, Any]] = []
    for source in selected_prediction_rows:
        if source.get("system_id") in CH10B_CONTROL_SYSTEMS:
            rows.append(_baseline_row(source, config, chapter10b_import_hash, registry_hash))
    pure_trace_rows = [row for row in selected_trace_rows if row.get("system_id") == CH10B_REFERENCE_SYSTEM]
    # PHASE2-LOG-007: Build ablation rows from Pure MAVS-GC governance traces.
    console.log("PHASE2-LOG-007", "Building Pure MAVS-GC ablation rows.", matrix_id=config["matrix_id"], pure_trace_rows=len(pure_trace_rows), ablations=len(specs))
    for source in pure_trace_rows:
        for spec in specs:
            rows.append(_ablation_row(source, spec, config, chapter10b_import_hash, registry_hash))
    rows = sorted(rows, key=lambda row: (row["dataset_id"], row["corruption_family"], _level_key(row["corruption_level"]), row["corruption_seed"], row["row_type"], row["system_id"], row["ablation_id"]))
    output_dir = root / config["output_dir"]
    output_prefix = config["output_prefix"]
    row_path = output_dir / f"{output_prefix}_ablation_rows.csv"
    trace_index_path = output_dir / f"{output_prefix}_trace_index.csv"
    run_manifests_path = output_dir / f"{output_prefix}_run_manifests.jsonl"
    manifest_path = output_dir / f"{output_prefix}_manifest.json"
    trace_index_rows = [_trace_index_record(row) for row in rows]
    run_manifest_rows = [_run_manifest_record(row) for row in rows]
    write_csv_rows(row_path, rows, ABLATION_ROW_FIELDS)
    write_csv_rows(trace_index_path, trace_index_rows, PHASE2_TRACE_INDEX_FIELDS)
    run_manifest_count = write_jsonl(run_manifests_path, run_manifest_rows)
    outputs = {
        "ablation_rows": row_path,
        "trace_index": trace_index_path,
        "run_manifests": run_manifests_path,
    }
    coverage = coverage_summary(rows)
    matrix_manifest = build_matrix_manifest(
        config=config,
        output_paths=outputs,
        row_count=len(rows),
        trace_row_count=len(trace_index_rows),
        run_manifest_count=run_manifest_count,
        ablation_count=len(specs),
        baseline_control_count=len(CH10B_CONTROL_SYSTEMS),
        coverage=coverage,
        chapter10b_import_hash=chapter10b_import_hash,
        registry_hash=registry_hash,
        experiment_config_hash=config["_config_sha256"],
    )
    write_matrix_manifest(manifest_path, matrix_manifest)
    # PHASE2-LOG-008: Complete one Phase 2 ablation matrix and record output hashes.
    console.log("PHASE2-LOG-008", "Completed Phase 2 matrix execution.", matrix_id=config["matrix_id"], rows=len(rows), trace_rows=len(trace_index_rows), manifest=str(manifest_path))
    return matrix_manifest


def _select_rows(rows: list[dict[str, str]], config: dict[str, Any]) -> list[dict[str, str]]:
    selected = [row for row in rows if row.get("split_label") == config["split_label"] and row.get("split") == config["split"]]
    if config.get("clean_only"):
        selected = [row for row in selected if float(row.get("corruption_level", "nan")) == float(config["required_corruption_level"])]
    return selected


def _common_fields(source: dict[str, str], config: dict[str, Any], chapter10b_import_hash: str, registry_hash: str) -> dict[str, Any]:
    specialist_ids = source.get("specialist_ids", "")
    return {
        "phase2_run_id": config["matrix_id"],
        "matrix_kind": config["matrix_kind"],
        "mode": config["mode"],
        "split_label": source.get("split_label", config["split_label"]),
        "split": source.get("split", config["split"]),
        "dataset_id": source.get("dataset_id", ""),
        "corruption_family": source.get("corruption_family", ""),
        "corruption_id": source.get("corruption_id", ""),
        "corruption_level": source.get("corruption_level", ""),
        "corruption_seed": source.get("corruption_seed", ""),
        "seed_role": source.get("seed_role", ""),
        "corruption_target_space": source.get("corruption_target_space", ""),
        "corruption_config_hash": source.get("corruption_config_hash", ""),
        "corruption_manifest_hash": source.get("corruption_manifest_hash", ""),
        "applied_corruption_manifest_path": source.get("applied_corruption_manifest_path", ""),
        "applied_corruption_manifest_file_sha256": source.get("applied_corruption_manifest_file_sha256", ""),
        "clean_input_bundle_hash": source.get("clean_input_bundle_hash", ""),
        "corrupted_input_bundle_hash": source.get("corrupted_input_bundle_hash", ""),
        "input_hash_clean": source.get("input_hash_clean", ""),
        "input_hash_corrupted": source.get("input_hash_corrupted", ""),
        "score_hash_clean": source.get("score_hash_clean", ""),
        "score_hash_corrupted": source.get("score_hash_corrupted", ""),
        "feature_mask_hash": source.get("feature_mask_hash", ""),
        "failed_specialists": source.get("failed_specialists", ""),
        "distribution_shift_descriptor": source.get("distribution_shift_descriptor", ""),
        "specialist_ids": specialist_ids,
        "specialist_count": source.get("specialist_count", ""),
        "specialist_composition_id": specialist_ids,
        "initialization_schedule_id": "chapter10b_frozen_initialization",
        "split_schedule_id": source.get("split", config["split"]),
        "corrupted_rows": source.get("corrupted_rows", ""),
        "chapter10b_import_manifest_sha256": chapter10b_import_hash,
        "registry_hash": registry_hash,
        "experiment_config_hash": config["_config_sha256"],
        "phase2_trace_schema_hash": phase2_trace_schema_hash(),
    }


def _baseline_row(source: dict[str, str], config: dict[str, Any], chapter10b_import_hash: str, registry_hash: str) -> dict[str, Any]:
    row = _common_fields(source, config, chapter10b_import_hash, registry_hash)
    row.update(
        {
            "system_id": source.get("system_id", ""),
            "ablation_id": f"CONTROL-{source.get('system_id', '')}",
            "row_type": "baseline_control",
            "upstream_system_id": source.get("system_id", ""),
            "prediction_path": source.get("prediction_path", ""),
            "prediction_sha256": source.get("prediction_sha256", ""),
            "prediction_payload_hash": source.get("prediction_payload_hash", ""),
            "prediction_rows": source.get("prediction_rows", ""),
            "upstream_trace_path": source.get("trace_path", ""),
            "upstream_trace_sha256": source.get("trace_sha256", ""),
            "upstream_trace_rows": source.get("trace_rows", ""),
            "upstream_trace_schema_hash": source.get("trace_schema_hash", ""),
            "trace_required": source.get("trace_required", "False"),
            "trace_format": source.get("trace_format", ""),
            "allowed_fields_changed": "",
            "forbidden_fields_changed": "",
        }
    )
    row["transform_execution_hash"] = transform_execution_hash(row, registry_hash, [])
    row["phase2_row_hash"] = row_hash(row)
    return row


def _ablation_row(source: dict[str, str], spec: Any, config: dict[str, Any], chapter10b_import_hash: str, registry_hash: str) -> dict[str, Any]:
    row = _common_fields(source, config, chapter10b_import_hash, registry_hash)
    row.update(
        {
            "system_id": CH10B_REFERENCE_SYSTEM,
            "ablation_id": spec.ablation_id,
            "row_type": "ablation",
            "upstream_system_id": CH10B_REFERENCE_SYSTEM,
            "prediction_path": "",
            "prediction_sha256": "",
            "prediction_payload_hash": "",
            "prediction_rows": source.get("trace_rows", ""),
            "upstream_trace_path": source.get("trace_path", ""),
            "upstream_trace_sha256": source.get("trace_sha256", ""),
            "upstream_trace_rows": source.get("trace_rows", ""),
            "upstream_trace_schema_hash": source.get("trace_schema_hash", ""),
            "trace_required": "True",
            "trace_format": source.get("trace_format", "columnar_npz"),
            "allowed_fields_changed": "|".join(spec.allowed_fields_changed),
            "forbidden_fields_changed": "|".join(spec.forbidden_fields_changed),
        }
    )
    row["transform_execution_hash"] = transform_execution_hash(row, registry_hash, spec.allowed_fields_changed)
    row["phase2_row_hash"] = row_hash(row)
    return row


def _trace_index_record(row: dict[str, Any]) -> dict[str, Any]:
    return {field: row.get(field, "") for field in PHASE2_TRACE_INDEX_FIELDS}


def _run_manifest_record(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "phase2_run_id": row["phase2_run_id"],
        "matrix_kind": row["matrix_kind"],
        "mode": row["mode"],
        "split_label": row["split_label"],
        "split": row["split"],
        "dataset_id": row["dataset_id"],
        "seed": row["corruption_seed"],
        "initialization_schedule_id": row["initialization_schedule_id"],
        "split_schedule_id": row["split_schedule_id"],
        "specialist_composition_id": row["specialist_composition_id"],
        "system_id": row["system_id"],
        "ablation_id": row["ablation_id"],
        "corruption_family": row["corruption_family"],
        "corruption_level": row["corruption_level"],
        "chapter10b_import_manifest_sha256": row["chapter10b_import_manifest_sha256"],
        "registry_hash": row["registry_hash"],
        "experiment_config_hash": row["experiment_config_hash"],
        "output_hashes": {
            "phase2_row_hash": row["phase2_row_hash"],
            "transform_execution_hash": row["transform_execution_hash"],
            "upstream_trace_sha256": row["upstream_trace_sha256"],
            "prediction_sha256": row["prediction_sha256"],
        },
    }


def _level_key(value: Any) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return -1.0

