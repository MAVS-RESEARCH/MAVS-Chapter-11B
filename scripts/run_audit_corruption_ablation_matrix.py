from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from mavs_ch11b.console import console
from mavs_ch11b.experiments.runner import run_phase2_matrix


def main() -> int:
    # PHASE2-LOG-015: Begin the audit corruption ablation matrix script.
    console.log("PHASE2-LOG-015", "Starting audit corruption ablation matrix script.")
    run_phase2_matrix(ROOT / "configs/experiments/audit_corruption_ablation_matrix.yaml", ROOT)
    # PHASE2-LOG-016: Finish the audit corruption ablation matrix script.
    console.log("PHASE2-LOG-016", "Finished audit corruption ablation matrix script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

