"""Validation of the frozen Chapter 10B foundation."""

from __future__ import annotations

import csv
from dataclasses import dataclass, asdict
import json
from pathlib import Path
from typing import Iterable

import numpy as np

from mavs_ch11b.adapters.ch10b_artifacts import REQUIRED_CH10B_RELATIVE_FILES, REQUIRED_TRACE_FIELDS
from mavs_ch11b.adapters.ch10b_source import get_git_commit, get_git_remote, load_source_config
from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json


@dataclass(frozen=True)
class ImportAuditResult:
    passed: bool
    ch10b_root: str
    ch10b_git_commit: str
    ch10b_remote: str | None
    verification_status: str
    artifact_inventory_path: str
    artifact_inventory_sha256: str
    artifact_inventory_total: int
    artifact_inventory_checked: int
    artifact_inventory_mismatches: list[dict]
    artifact_inventory_missing: list[str]
    required_files_missing: list[str]
    required_file_hashes: dict[str, str]
    stress_manifest_summaries: dict[str, dict]
    metric_manifest_summaries: dict[str, dict]
    corruption_grid_summary: dict
    trace_index_summaries: dict[str, dict]
    trace_sample_summary: dict
    manifest_payload_sha256: str

    def to_dict(self) -> dict:
        return asdict(self)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def parse_verification_status(report_path: Path) -> str:
    text = report_path.read_text(encoding="utf-8")
    if "Overall status: `pass`" in text:
        return "pass"
    if "Overall status:" in text:
        return "non_pass"
    return "unknown"


def verify_artifact_inventory(root: Path, inventory_path: Path) -> tuple[int, list[dict], list[str]]:
    inventory = read_json(inventory_path)
    mismatches: list[dict] = []
    missing: list[str] = []
    artifacts = inventory.get("artifacts", [])
    # PHASE1-LOG-004: Hash-check every artifact listed in the Chapter 10B inventory.
    console.log("PHASE1-LOG-004", "Verifying Chapter 10B artifact inventory hashes.", artifacts=len(artifacts))
    for artifact in artifacts:
        relative = artifact["path"]
        path = root / Path(relative)
        if not path.exists():
            missing.append(relative)
            continue
        actual = sha256_file(path)
        expected = artifact["sha256"]
        if actual != expected:
            mismatches.append({"path": relative, "expected": expected, "actual": actual})
    return len(artifacts), mismatches, missing


def collect_required_file_hashes(root: Path, required_files: Iterable[str]) -> tuple[dict[str, str], list[str]]:
    hashes: dict[str, str] = {}
    missing: list[str] = []
    # PHASE1-LOG-005: Verify the required Chapter 10B files named by the WorkPlan.
    console.log("PHASE1-LOG-005", "Checking required Chapter 10B files.")
    for relative in required_files:
        path = root / Path(relative)
        if not path.exists():
            missing.append(relative)
        else:
            hashes[relative] = sha256_file(path)
    return hashes, missing


def read_csv_header(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        return next(reader)


def summarize_run_manifest(path: Path) -> dict:
    manifest = read_json(path)
    return {
        "path": str(path),
        "run_id": manifest.get("run_id"),
        "run_status": manifest.get("run_status"),
        "run_mode": manifest.get("run_mode"),
        "split_label": manifest.get("split_label"),
        "system_run_count": manifest.get("system_run_count"),
        "governance_trace_artifact_count": manifest.get("governance_trace_artifact_count"),
        "trace_index_sha256": manifest.get("trace_index_sha256"),
    }


def summarize_metric_manifest(path: Path) -> dict:
    manifest = read_json(path)
    return {
        "path": str(path),
        "split_label": manifest.get("split_label"),
        "metric_rows": manifest.get("metric_rows"),
        "metric_rows_sha256": manifest.get("metric_rows_sha256"),
        "severity_rows": manifest.get("severity_rows"),
        "threshold_rows": manifest.get("threshold_rows"),
    }


def summarize_trace_index(path: Path) -> dict:
    header = read_csv_header(path)
    required_columns = {
        "run_id",
        "dataset_id",
        "system_id",
        "corruption_family",
        "corruption_level",
        "trace_path",
        "trace_sha256",
        "trace_rows",
        "trace_schema_hash",
        "specialist_ids",
        "specialist_count",
    }
    missing_columns = sorted(required_columns - set(header))
    row_count = 0
    first_pure_trace: str | None = None
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            row_count += 1
            if first_pure_trace is None and row.get("system_id") == "pure_mavs_gc":
                first_pure_trace = row.get("trace_path")
    return {
        "path": str(path),
        "header_columns": header,
        "missing_required_columns": missing_columns,
        "index_rows": row_count,
        "first_pure_mavs_gc_trace": first_pure_trace,
    }


def summarize_trace_sample(trace_path: Path) -> dict:
    # PHASE1-LOG-006: Inspect a Pure MAVS-GC trace sample for formal MAVS governance fields.
    console.log("PHASE1-LOG-006", "Inspecting sample Pure MAVS-GC trace schema.", trace_path=str(trace_path))
    with np.load(trace_path, allow_pickle=False) as data:
        fields = sorted(data.files)
        missing = sorted(REQUIRED_TRACE_FIELDS - set(fields))
        shapes = {field: list(data[field].shape) for field in fields}
        dtypes = {field: str(data[field].dtype) for field in fields}
    return {
        "path": str(trace_path),
        "fields": fields,
        "missing_required_fields": missing,
        "shapes": shapes,
        "dtypes": dtypes,
    }


def detect_training_artifacts(root: Path) -> list[str]:
    forbidden_suffixes = {".pkl", ".pickle", ".joblib", ".pt", ".pth", ".onnx", ".ckpt", ".h5"}
    findings: list[str] = []
    for path in root.rglob("*"):
        if ".git" in path.parts or "__pycache__" in path.parts or ".pytest_cache" in path.parts:
            continue
        if path.is_file() and path.suffix.lower() in forbidden_suffixes:
            findings.append(str(path.relative_to(root)))
    return findings


def build_import_audit(ch10b_root: Path, config_path: Path) -> ImportAuditResult:
    config = load_source_config(config_path)
    required_files = config.get("required_files") or REQUIRED_CH10B_RELATIVE_FILES
    if not ch10b_root.exists():
        raise FileNotFoundError(f"Chapter 10B root does not exist: {ch10b_root}")
    # PHASE1-LOG-007: Start immutable Chapter 10B foundation audit.
    console.log("PHASE1-LOG-007", "Starting Chapter 10B foundation audit.", ch10b_root=str(ch10b_root))
    git_commit = get_git_commit(ch10b_root)
    remote = get_git_remote(ch10b_root)
    required_hashes, required_missing = collect_required_file_hashes(ch10b_root, required_files)
    verification_status = parse_verification_status(ch10b_root / "results/reports/verification_report.md")
    inventory_path = ch10b_root / "results/reports/artifact_inventory.json"
    inventory_sha = sha256_file(inventory_path)
    inventory_count, inventory_mismatches, inventory_missing = verify_artifact_inventory(ch10b_root, inventory_path)
    stress_manifests = {
        "locked": summarize_run_manifest(ch10b_root / "results/stress_runs/phase3_locked_full_v1_run_manifest.json"),
        "audit": summarize_run_manifest(ch10b_root / "results/stress_runs/phase3_audit_full_v1_run_manifest.json"),
    }
    metric_manifests = {
        "locked": summarize_metric_manifest(ch10b_root / "results/metrics/locked_corruption/metric_manifest.json"),
        "audit": summarize_metric_manifest(ch10b_root / "results/metrics/audit_corruption/metric_manifest.json"),
    }
    corruption_grid = read_json(ch10b_root / "results/corruption_manifests/corruption_grid_manifest.json")
    corruption_summary = {
        "datasets": corruption_grid.get("datasets", []),
        "corruption_families": corruption_grid.get("corruption_families", []),
        "levels": corruption_grid.get("levels", []),
        "definition_count": corruption_grid.get("definition_count"),
        "primary_seeds": corruption_grid.get("primary_seeds", []),
        "audit_seeds": corruption_grid.get("audit_seeds", []),
        "shadow_verification_seeds": corruption_grid.get("shadow_verification_seeds", []),
    }
    trace_indexes = {
        "locked": summarize_trace_index(ch10b_root / "results/stress_runs/phase3_locked_full_v1_trace_index.csv"),
        "audit": summarize_trace_index(ch10b_root / "results/stress_runs/phase3_audit_full_v1_trace_index.csv"),
    }
    sample_trace_path = Path(trace_indexes["locked"]["first_pure_mavs_gc_trace"] or "")
    trace_sample = summarize_trace_sample(sample_trace_path)
    passed = (
        verification_status == config.get("required_verification_status", "pass")
        and not required_missing
        and not inventory_mismatches
        and not inventory_missing
        and not trace_sample["missing_required_fields"]
        and all(not summary["missing_required_columns"] for summary in trace_indexes.values())
    )
    payload_for_hash = {
        "ch10b_root": str(ch10b_root),
        "ch10b_git_commit": git_commit,
        "artifact_inventory_sha256": inventory_sha,
        "required_file_hashes": required_hashes,
        "stress_manifest_summaries": stress_manifests,
        "metric_manifest_summaries": metric_manifests,
        "corruption_grid_summary": corruption_summary,
        "trace_index_summaries": trace_indexes,
        "trace_sample_summary": trace_sample,
    }
    manifest_hash = sha256_json(payload_for_hash)
    # PHASE1-LOG-008: Complete the Chapter 10B foundation audit and record pass status.
    console.log("PHASE1-LOG-008", "Completed Chapter 10B foundation audit.", passed=passed, manifest_payload_sha256=manifest_hash)
    return ImportAuditResult(
        passed=passed,
        ch10b_root=str(ch10b_root),
        ch10b_git_commit=git_commit,
        ch10b_remote=remote,
        verification_status=verification_status,
        artifact_inventory_path=str(inventory_path),
        artifact_inventory_sha256=inventory_sha,
        artifact_inventory_total=inventory_count,
        artifact_inventory_checked=inventory_count - len(inventory_missing),
        artifact_inventory_mismatches=inventory_mismatches,
        artifact_inventory_missing=inventory_missing,
        required_files_missing=required_missing,
        required_file_hashes=required_hashes,
        stress_manifest_summaries=stress_manifests,
        metric_manifest_summaries=metric_manifests,
        corruption_grid_summary=corruption_summary,
        trace_index_summaries=trace_indexes,
        trace_sample_summary=trace_sample,
        manifest_payload_sha256=manifest_hash,
    )

