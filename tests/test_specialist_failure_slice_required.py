import csv
import json
from pathlib import Path

from mavs_ch11b.verification.hash_utils import sha256_file


def test_specialist_failure_slice_is_required_and_complete():
    manifest = json.loads(Path("results/metrics/contribution/specialist_failure_manifest.json").read_text(encoding="utf-8"))
    path = Path(manifest["output"])
    with path.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert manifest["rows"] == 5400
    assert len(rows) == 5400
    assert sha256_file(path) == manifest["output_sha256"]
    assert {row["corruption_family"] for row in rows} == {"specialist_failure"}
    assert {row["mode"] for row in rows} == {"locked", "audit"}
    assert {row["matrix_kind"] for row in rows} == {"clean", "corruption"}
    assert {row["ablation_id"] for row in rows} == {f"ABL-{index:03d}" for index in range(1, 16)}
