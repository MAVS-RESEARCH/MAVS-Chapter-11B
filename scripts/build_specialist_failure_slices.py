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
from mavs_ch11b.verification.hash_utils import sha256_file, sha256_json, write_json


SOURCE = ROOT / "results/metrics/contribution/component_contribution_scores.csv"
OUTPUT = ROOT / "results/metrics/contribution/specialist_failure_slices.csv"
MANIFEST = ROOT / "results/metrics/contribution/specialist_failure_manifest.json"


def main() -> int:
    started = time.perf_counter()
    # PHASE3-LOG-012: Load contribution scores for the mandatory specialist-failure slice.
    console.log("PHASE3-LOG-012", "Loading contribution rows for specialist-failure slice.", source=str(SOURCE))
    rows = read_csv_rows(SOURCE)
    sliced = [row for row in rows if row["corruption_family"] == "specialist_failure"]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    write_csv_rows(OUTPUT, sliced, list(rows[0].keys()) if rows else [])
    manifest = {
        "phase": "phase3",
        "schema_version": "phase3.1",
        "source": str(SOURCE),
        "source_sha256": sha256_file(SOURCE),
        "slice": "specialist_failure",
        "rows": len(sliced),
        "output": str(OUTPUT),
        "output_sha256": sha256_file(OUTPUT),
        "model_training_performed": False,
        "runtime_seconds": round(time.perf_counter() - started, 6),
    }
    manifest["manifest_payload_sha256"] = sha256_json(manifest)
    write_json(MANIFEST, manifest)
    # PHASE3-LOG-013: Write the specialist-failure slice table and manifest.
    console.log("PHASE3-LOG-013", "Wrote specialist-failure slice.", rows=len(sliced), manifest=str(MANIFEST))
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
