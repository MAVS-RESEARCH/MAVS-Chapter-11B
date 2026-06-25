import csv
from pathlib import Path


CI_PATHS = (
    Path("results/metrics/locked_clean/confidence_intervals.csv"),
    Path("results/metrics/audit_clean/confidence_intervals.csv"),
    Path("results/metrics/locked_corruption/confidence_intervals.csv"),
    Path("results/metrics/audit_corruption/confidence_intervals.csv"),
)


def test_confidence_intervals_are_generated_where_sample_size_permits():
    for path in CI_PATHS:
        with path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        assert rows
        for row in rows[:1000]:
            mean = float(row["mean"])
            lower = float(row["ci_lower"])
            upper = float(row["ci_upper"])
            assert int(row["sample_size"]) >= 2
            assert lower <= mean <= upper
            assert int(row["bootstrap_resamples"]) == 499
