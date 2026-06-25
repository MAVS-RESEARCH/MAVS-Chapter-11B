"""Command-line entry point for Phase 1 utilities."""

from __future__ import annotations

import argparse
from pathlib import Path

from mavs_ch11b.adapters.ch10b_source import locate_ch10b_root
from mavs_ch11b.ablations.registry import build_locked_registry
from mavs_ch11b.console import console
from mavs_ch11b.verification.hash_utils import write_json
from mavs_ch11b.verification.import_audit import build_import_audit


def main() -> int:
    parser = argparse.ArgumentParser(description="MAVS Chapter 11B Phase 1 utilities.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("import-ch10b", help="Validate and record the Chapter 10B foundation.")
    subparsers.add_parser("build-registry", help="Build and lock the ablation registry.")
    args = parser.parse_args()
    if args.command == "import-ch10b":
        root = locate_ch10b_root()
        result = build_import_audit(root, Path("configs/ch10b_import/source.yaml"))
        write_json(Path("results/ch10b_import/ch10b_import_manifest.json"), result.to_dict())
        # PHASE1-LOG-012: CLI completed the Chapter 10B import command.
        console.log("PHASE1-LOG-012", "CLI wrote Chapter 10B import manifest.", passed=result.passed)
        return 0 if result.passed else 1
    if args.command == "build-registry":
        manifest = build_locked_registry(Path("configs/ablations/ablation_registry.yaml"), Path("results/ablation_registry"))
        # PHASE1-LOG-013: CLI completed the ablation registry lock command.
        console.log("PHASE1-LOG-013", "CLI wrote ablation registry manifest.", registry_hash=manifest["registry_hash"])
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

