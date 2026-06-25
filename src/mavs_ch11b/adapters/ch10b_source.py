"""Chapter 10B source location and repository metadata."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
from typing import Mapping

import yaml

from mavs_ch11b.console import console

DEFAULT_CONFIG_PATH = Path("configs/ch10b_import/source.yaml")


def load_source_config(config_path: Path = DEFAULT_CONFIG_PATH) -> dict:
    # PHASE1-LOG-001: Load the configured Chapter 10B source contract.
    console.log("PHASE1-LOG-001", "Loading Chapter 10B source configuration.", config_path=str(config_path))
    if not config_path.exists():
        raise FileNotFoundError(f"Missing Chapter 10B source config: {config_path}")
    return yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}


def locate_ch10b_root(config_path: Path = DEFAULT_CONFIG_PATH, env: Mapping[str, str] | None = None) -> Path:
    config = load_source_config(config_path)
    environment = env if env is not None else os.environ
    env_var = config.get("environment_variable", "MAVS_CH10B_ROOT")
    candidate = environment.get(env_var) or config.get("default_ch10b_root")
    if not candidate:
        raise ValueError("No Chapter 10B root configured.")
    root = Path(candidate).expanduser().resolve()
    # PHASE1-LOG-002: Resolve the Chapter 10B source root before import validation.
    console.log("PHASE1-LOG-002", "Resolved Chapter 10B source root.", root=str(root), env_var=env_var)
    return root


def get_git_commit(root: Path) -> str:
    # PHASE1-LOG-003: Read the upstream Chapter 10B git commit for immutable provenance.
    console.log("PHASE1-LOG-003", "Reading Chapter 10B git commit.", root=str(root))
    completed = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


def get_git_remote(root: Path) -> str | None:
    completed = subprocess.run(
        ["git", "-C", str(root), "remote", "get-url", "origin"],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        return None
    return completed.stdout.strip()

