from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mavs_ch11b.adapters.ch10b_source import locate_ch10b_root
from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import write_json
from mavs_ch11b.verification.import_audit import build_import_audit


def write_report(path: Path, manifest: dict) -> None:
    lines = [
        "# MAVS Chapter 11B Phase 1 Chapter 10B Import Report",
        "",
        f"Overall status: `{'pass' if manifest['passed'] else 'fail'}`",
        "",
        f"Chapter 10B root: `{manifest['ch10b_root']}`",
        f"Chapter 10B git commit: `{manifest['ch10b_git_commit']}`",
        f"Chapter 10B verification status: `{manifest['verification_status']}`",
        f"Artifact inventory total: `{manifest['artifact_inventory_total']}`",
        f"Artifact inventory checked: `{manifest['artifact_inventory_checked']}`",
        f"Artifact inventory mismatches: `{len(manifest['artifact_inventory_mismatches'])}`",
        f"Artifact inventory missing: `{len(manifest['artifact_inventory_missing'])}`",
        f"Required files missing: `{len(manifest['required_files_missing'])}`",
        f"Trace sample missing fields: `{manifest['trace_sample_summary']['missing_required_fields']}`",
        f"Manifest payload SHA-256: `{manifest['manifest_payload_sha256']}`",
        "",
        "No Chapter 11B model training was performed.",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    # PHASE1-LOG-014: Begin the standalone Chapter 10B foundation import script.
    console.log("PHASE1-LOG-014", "Starting standalone Chapter 10B foundation import script.")
    ch10b_root = locate_ch10b_root(ROOT / "configs/ch10b_import/source.yaml")
    result = build_import_audit(ch10b_root, ROOT / "configs/ch10b_import/source.yaml")
    manifest = result.to_dict()
    manifest_path = ROOT / "results/ch10b_import/ch10b_import_manifest.json"
    report_path = ROOT / "results/ch10b_import/ch10b_import_report.md"
    write_json(manifest_path, manifest)
    write_report(report_path, manifest)
    # PHASE1-LOG-015: Finish the standalone Chapter 10B foundation import script.
    console.log("PHASE1-LOG-015", "Finished standalone Chapter 10B foundation import script.", passed=result.passed, manifest=str(manifest_path), report=str(report_path))
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

