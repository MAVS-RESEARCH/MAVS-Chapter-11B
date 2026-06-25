import json
from pathlib import Path

from mavs_ch11b.ablations.registry import build_locked_registry
from mavs_ch11b.verification.hash_utils import sha256_file


def test_ablation_registry_manifest_is_hash_locked():
    manifest = build_locked_registry(Path("configs/ablations/ablation_registry.yaml"), Path("results/ablation_registry"))
    manifest_path = Path("results/ablation_registry/ablation_registry_manifest.json")
    locked_path = Path("results/ablation_registry/ablation_registry_locked.yaml")
    loaded = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert loaded["registry_hash"] == manifest["registry_hash"]
    assert loaded["locked_registry_sha256"] == sha256_file(locked_path)
    assert loaded["locked_before_execution"] is True
    assert loaded["ablation_count"] == 16

