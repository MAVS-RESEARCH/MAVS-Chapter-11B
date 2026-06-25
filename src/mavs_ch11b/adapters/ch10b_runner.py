"""Frozen Chapter 10B index adapter for Phase 2 matrix execution."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import sha256_file


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    # PHASE2-LOG-001: Load a frozen Chapter 10B CSV index for Phase 2 execution.
    console.log("PHASE2-LOG-001", "Loading Chapter 10B CSV index.", path=str(path))
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv_rows(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    # PHASE2-LOG-002: Write a deterministic Phase 2 CSV artifact.
    console.log("PHASE2-LOG-002", "Writing Phase 2 CSV artifact.", path=str(path), rows=len(rows))
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def verify_source_hash(root: Path, relative_path: str, expected_hash: str | None = None) -> str:
    path = root / relative_path
    actual = sha256_file(path)
    if expected_hash is not None and actual != expected_hash:
        raise ValueError(f"Source hash mismatch for {relative_path}: expected {expected_hash}, actual {actual}")
    return actual

