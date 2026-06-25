"""Governance state records for MAVS-GC ablation execution."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np


@dataclass(frozen=True)
class GovernanceState:
    """Columnar governance state required by Chapter 11B ablations."""

    r: Any
    w: Any
    z: Any
    a: Any
    m: Any
    theta: Any
    R: Any
    decision: Any
    rejection: Any
    hard_veto: Any
    trace_metadata: dict[str, Any]

    @classmethod
    def from_npz(cls, path: Path) -> "GovernanceState":
        with np.load(path, allow_pickle=False) as loaded:
            required = {"r", "w", "z", "a", "m", "theta", "R", "decision", "hard_veto", "metadata_json"}
            missing = sorted(required - set(loaded.files))
            if missing:
                raise ValueError(f"Trace is missing governance fields {missing}: {path}")
            decision = np.asarray(loaded["decision"])
            rejection = np.asarray(decision < 0, dtype=np.bool_)
            return cls(
                r=np.asarray(loaded["r"]),
                w=np.asarray(loaded["w"]),
                z=np.asarray(loaded["z"]),
                a=np.asarray(loaded["a"]),
                m=np.asarray(loaded["m"]),
                theta=np.asarray(loaded["theta"]),
                R=np.asarray(loaded["R"]),
                decision=decision,
                rejection=rejection,
                hard_veto=np.asarray(loaded["hard_veto"]),
                trace_metadata={"metadata_json": str(loaded["metadata_json"])},
            )


GOVERNANCE_STATE_FIELDS = [
    "r",
    "w",
    "z",
    "a",
    "m",
    "theta",
    "R",
    "decision",
    "rejection",
    "hard_veto",
    "trace_metadata",
]

