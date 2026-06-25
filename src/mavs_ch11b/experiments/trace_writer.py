"""Phase 2 trace index construction and deterministic trace execution hashes."""

from __future__ import annotations

from typing import Any

from mavs_ch11b.experiments.governance_state import GOVERNANCE_STATE_FIELDS
from mavs_ch11b.verification.hash_utils import sha256_json


PHASE2_TRACE_INDEX_FIELDS = [
    "phase2_run_id",
    "matrix_kind",
    "mode",
    "split_label",
    "split",
    "dataset_id",
    "system_id",
    "ablation_id",
    "row_type",
    "corruption_family",
    "corruption_id",
    "corruption_level",
    "corruption_seed",
    "seed_role",
    "initialization_schedule_id",
    "split_schedule_id",
    "specialist_composition_id",
    "specialist_ids",
    "specialist_count",
    "upstream_trace_path",
    "upstream_trace_sha256",
    "upstream_trace_schema_hash",
    "phase2_trace_schema_hash",
    "transform_execution_hash",
    "trace_required",
    "trace_format",
    "phase2_row_hash",
]


def phase2_trace_schema_hash() -> str:
    return sha256_json({"schema_version": "phase2.1", "fields": GOVERNANCE_STATE_FIELDS})


def transform_execution_hash(row: dict[str, Any], registry_hash: str, allowed_fields: list[str]) -> str:
    payload = {
        "registry_hash": registry_hash,
        "ablation_id": row.get("ablation_id"),
        "system_id": row.get("system_id"),
        "row_type": row.get("row_type"),
        "upstream_trace_sha256": row.get("upstream_trace_sha256"),
        "input_hash_clean": row.get("input_hash_clean"),
        "input_hash_corrupted": row.get("input_hash_corrupted"),
        "score_hash_clean": row.get("score_hash_clean"),
        "score_hash_corrupted": row.get("score_hash_corrupted"),
        "corruption_manifest_hash": row.get("corruption_manifest_hash"),
        "corruption_seed": row.get("corruption_seed"),
        "specialist_ids": row.get("specialist_ids"),
        "allowed_fields_changed": sorted(allowed_fields),
        "schema_hash": phase2_trace_schema_hash(),
    }
    return sha256_json(payload)


def row_hash(row: dict[str, Any]) -> str:
    payload = {key: value for key, value in row.items() if key != "phase2_row_hash"}
    return sha256_json(payload)

