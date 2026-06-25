import csv
import json
from pathlib import Path

from mavs_ch11b.verification.hash_utils import sha256_file


def test_high_corruption_slice_uses_threshold_and_is_complete():
    manifest = json.loads(Path("results/metrics/contribution/high_corruption_manifest.json").read_text(encoding="utf-8"))
    path = Path(manifest["output"])
    with path.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert manifest["threshold"] == 0.6
    assert manifest["rows"] == 16200
    assert len(rows) == 16200
    assert sha256_file(path) == manifest["output_sha256"]
    assert {row["mode"] for row in rows} == {"locked", "audit"}
    assert {row["matrix_kind"] for row in rows} == {"corruption"}
    assert {float(row["corruption_level"]) for row in rows} == {0.6, 0.8, 1.0}
    assert all(float(row["corruption_level"]) >= 0.6 for row in rows)
