"""Load, validate, and lock the Chapter 11B ablation registry."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

import yaml

from mavs_ch11b.ablations.spec import AblationSpec
from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json, write_json

MINIMUM_ABLATION_IDS = {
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


def load_registry_file(path: Path) -> dict[str, Any]:
    # PHASE1-LOG-009: Load the pre-execution Chapter 11B ablation registry.
    console.log("PHASE1-LOG-009", "Loading ablation registry.", path=str(path))
    if not path.exists():
        raise FileNotFoundError(f"Missing ablation registry: {path}")
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def validate_registry_payload(payload: dict[str, Any]) -> list[AblationSpec]:
    raw_entries = payload.get("ablations") or []
    specs = [AblationSpec.from_mapping(entry) for entry in raw_entries]
    ids = [spec.ablation_id for spec in specs]
    duplicates = sorted({ablation_id for ablation_id in ids if ids.count(ablation_id) > 1})
    if duplicates:
        raise ValueError(f"Duplicate ablation ids: {duplicates}")
    missing = sorted(MINIMUM_ABLATION_IDS - set(ids))
    if missing:
        raise ValueError(f"Registry is missing required ablations: {missing}")
    return specs


def compute_entry_config_hash(entry: dict[str, Any]) -> str:
    payload = deepcopy(entry)
    payload["config_hash"] = "computed"
    payload["registry_hash"] = "computed"
    return sha256_json(payload)


def build_locked_registry(source_path: Path, output_dir: Path) -> dict[str, Any]:
    payload = load_registry_file(source_path)
    specs = validate_registry_payload(payload)
    # PHASE1-LOG-010: Compute per-ablation config hashes before writing the locked registry.
    console.log("PHASE1-LOG-010", "Computing ablation config hashes.", ablation_count=len(specs))
    locked_payload = deepcopy(payload)
    locked_entries = locked_payload["ablations"]
    for entry in locked_entries:
        entry["config_hash"] = compute_entry_config_hash(entry)
    registry_hash = sha256_json({"schema_version": locked_payload.get("schema_version"), "ablations": locked_entries})
    for entry in locked_entries:
        entry["registry_hash"] = registry_hash
        entry["locked_manifest_path"] = "results/ablation_registry/ablation_registry_manifest.json"
    locked_payload["registry_hash"] = registry_hash
    locked_payload["source_registry_sha256"] = sha256_file(source_path)
    locked_payload["locked_before_execution"] = True
    locked_path = output_dir / "ablation_registry_locked.yaml"
    manifest_path = output_dir / "ablation_registry_manifest.json"
    output_dir.mkdir(parents=True, exist_ok=True)
    locked_path.write_text(yaml.safe_dump(locked_payload, sort_keys=False), encoding="utf-8")
    locked_sha = sha256_file(locked_path)
    manifest = {
        "schema_version": "1.0",
        "phase": "phase1",
        "source_registry_path": str(source_path),
        "source_registry_sha256": sha256_file(source_path),
        "locked_registry_path": str(locked_path),
        "locked_registry_sha256": locked_sha,
        "registry_hash": registry_hash,
        "ablation_count": len(locked_entries),
        "minimum_ablation_ids_present": sorted(MINIMUM_ABLATION_IDS),
        "ablation_ids": [entry["ablation_id"] for entry in locked_entries],
        "locked_before_execution": True,
        "result_dependent_inputs": [],
        "no_post_hoc_tuning": True,
    }
    write_json(manifest_path, manifest)
    # PHASE1-LOG-011: Write the locked ablation registry and manifest.
    console.log("PHASE1-LOG-011", "Wrote locked ablation registry.", registry_hash=registry_hash, locked_registry=str(locked_path), manifest=str(manifest_path))
    return manifest


def registry_mentions_result_metrics(payload: dict[str, Any]) -> bool:
    forbidden_fragments = ("results/metrics", "robustness_tables", "system_deltas", "metric_rows.csv")
    for entry in payload.get("ablations") or []:
        for key, value in entry.items():
            if key == "locked_manifest_path":
                continue
            text = str(value)
            if any(fragment in text for fragment in forbidden_fragments):
                return True
    return False

