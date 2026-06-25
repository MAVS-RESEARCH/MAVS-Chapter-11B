from pathlib import Path

from mavs_ch11b.ablations.registry import MINIMUM_ABLATION_IDS, load_registry_file, validate_registry_payload


def test_ablation_registry_contains_all_required_entries():
    payload = load_registry_file(Path("configs/ablations/ablation_registry.yaml"))
    specs = validate_registry_payload(payload)
    ids = {spec.ablation_id for spec in specs}
    assert MINIMUM_ABLATION_IDS <= ids
    assert len(specs) == 16

