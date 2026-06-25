import csv
from pathlib import Path


def test_full_trace_stability_is_one_and_no_trace_persistence_is_zero():
    checked_full = 0
    checked_no_trace = 0
    for path in (
        Path("results/metrics/locked_clean/metric_rows.csv"),
        Path("results/metrics/audit_clean/metric_rows.csv"),
        Path("results/metrics/locked_corruption/metric_rows.csv"),
        Path("results/metrics/audit_corruption/metric_rows.csv"),
    ):
        with path.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["row_type"] != "ablation":
                    continue
                if row["ablation_id"] == "FULL-000":
                    assert float(row["trace_stability"]) == 1.0
                    assert row["trace_available"] == "True"
                    checked_full += 1
                if row["ablation_id"] == "ABL-014":
                    assert float(row["trace_stability"]) == 0.0
                    assert row["trace_available"] == "False"
                    checked_no_trace += 1
    assert checked_full == 3240
    assert checked_no_trace == 3240
