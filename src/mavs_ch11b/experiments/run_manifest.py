"""Phase 2 immutable per-run manifest writing."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable

from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json, write_json


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=True) + "\n")
            count += 1
    return count


def build_matrix_manifest(
    *,
    config: dict[str, Any],
    output_paths: dict[str, Path],
    row_count: int,
    trace_row_count: int,
    run_manifest_count: int,
    ablation_count: int,
    baseline_control_count: int,
    coverage: dict[str, Any],
    chapter10b_import_hash: str,
    registry_hash: str,
    experiment_config_hash: str,
) -> dict[str, Any]:
    manifest = {
        "schema_version": "1.0",
        "phase": "phase2",
        "matrix_id": config["matrix_id"],
        "matrix_kind": config["matrix_kind"],
        "mode": config["mode"],
        "split_label": config["split_label"],
        "split": config["split"],
        "chapter10b_import_manifest_sha256": chapter10b_import_hash,
        "registry_hash": registry_hash,
        "experiment_config_hash": experiment_config_hash,
        "row_count": row_count,
        "trace_index_rows": trace_row_count,
        "run_manifest_records": run_manifest_count,
        "ablation_count": ablation_count,
        "baseline_control_count": baseline_control_count,
        "coverage": coverage,
        "outputs": {name: str(path) for name, path in output_paths.items()},
    }
    manifest["output_hashes"] = {name: sha256_file(path) for name, path in output_paths.items() if path.exists()}
    manifest["manifest_payload_sha256"] = sha256_json({key: value for key, value in manifest.items() if key != "manifest_payload_sha256"})
    return manifest


def write_matrix_manifest(path: Path, manifest: dict[str, Any]) -> None:
    write_json(path, manifest)

