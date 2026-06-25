"""Phase 2 ablation matrix configuration and coverage helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from mavs_ch11b.ablations.registry import load_registry_file, validate_registry_payload
from mavs_ch11b.adapters.ch10b_systems import CH10B_CONTROL_SYSTEMS
from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import sha256_file


def load_experiment_config(path: Path) -> dict[str, Any]:
    # PHASE2-LOG-003: Load a Phase 2 ablation matrix configuration.
    console.log("PHASE2-LOG-003", "Loading Phase 2 matrix configuration.", path=str(path))
    payload = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    payload["_config_path"] = str(path)
    payload["_config_sha256"] = sha256_file(path)
    return payload


def load_locked_ablation_specs(path: Path) -> tuple[list[Any], str]:
    # PHASE2-LOG-004: Load the locked Phase 1 ablation registry for matrix execution.
    console.log("PHASE2-LOG-004", "Loading locked ablation registry.", path=str(path))
    payload = load_registry_file(path)
    specs = validate_registry_payload(payload)
    registry_hash = str(payload.get("registry_hash") or "")
    if not registry_hash:
        raise ValueError(f"Locked registry is missing registry_hash: {path}")
    return specs, registry_hash


def coverage_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    def unique(field: str) -> list[Any]:
        values = sorted({row.get(field, "") for row in rows if row.get(field, "") != ""}, key=str)
        return values

    return {
        "datasets": unique("dataset_id"),
        "systems": unique("system_id"),
        "ablation_ids": unique("ablation_id"),
        "corruption_families": unique("corruption_family"),
        "corruption_levels": unique("corruption_level"),
        "corruption_seeds": unique("corruption_seed"),
        "splits": unique("split"),
        "specialist_compositions": unique("specialist_composition_id"),
        "baseline_controls": [system for system in CH10B_CONTROL_SYSTEMS if any(row.get("system_id") == system for row in rows)],
    }

