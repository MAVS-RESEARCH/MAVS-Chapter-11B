from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mavs_ch11b.ablations.registry import build_locked_registry
from mavs_ch11b.console import console


def main() -> int:
    # PHASE1-LOG-016: Begin the standalone ablation registry lock script.
    console.log("PHASE1-LOG-016", "Starting standalone ablation registry lock script.")
    manifest = build_locked_registry(ROOT / "configs/ablations/ablation_registry.yaml", ROOT / "results/ablation_registry")
    # PHASE1-LOG-017: Finish the standalone ablation registry lock script.
    console.log("PHASE1-LOG-017", "Finished standalone ablation registry lock script.", registry_hash=manifest["registry_hash"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

