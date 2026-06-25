"""Chapter 10B artifact constants and path helpers."""

from __future__ import annotations

from pathlib import Path


REQUIRED_CH10B_RELATIVE_FILES = [
    "WorkPlan.md",
    "Path.md",
    "results/reports/artifact_inventory.json",
    "results/reports/verification_report.md",
    "results/reports/robustness_report.md",
    "results/reports/robustness_tables.csv",
    "results/reports/robustness_system_deltas.csv",
    "results/reports/robustness_reproducibility_manifest.json",
    "results/corruption_manifests/corruption_grid_manifest.json",
    "results/stress_runs/phase3_locked_full_v1_run_manifest.json",
    "results/stress_runs/phase3_audit_full_v1_run_manifest.json",
    "results/stress_runs/phase3_locked_full_v1_trace_index.csv",
    "results/stress_runs/phase3_audit_full_v1_trace_index.csv",
    "results/metrics/locked_corruption/metric_manifest.json",
    "results/metrics/audit_corruption/metric_manifest.json",
]

REQUIRED_TRACE_FIELDS = {"r", "w", "z", "a", "m", "theta", "R", "decision", "hard_veto"}


def resolve_ch10b_path(root: Path, relative_path: str) -> Path:
    return root / Path(relative_path)

