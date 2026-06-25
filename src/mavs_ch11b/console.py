"""Structured console instrumentation for Phase 1 research operations."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import json


@dataclass(frozen=True)
class ResearchConsole:
    """Emit machine-readable console messages with explicit step identifiers."""

    component: str = "mavs_ch11b"

    def log(self, step: str, message: str, **fields: object) -> None:
        payload = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "component": self.component,
            "step": step,
            "message": message,
            **fields,
        }
        print(f"console.log {json.dumps(payload, sort_keys=True, default=str)}")


console = ResearchConsole()

