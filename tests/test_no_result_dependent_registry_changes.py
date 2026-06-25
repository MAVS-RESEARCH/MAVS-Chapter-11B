from pathlib import Path

from mavs_ch11b.ablations.registry import load_registry_file, registry_mentions_result_metrics


def test_registry_does_not_depend_on_result_metrics():
    payload = load_registry_file(Path("configs/ablations/ablation_registry.yaml"))
    assert registry_mentions_result_metrics(payload) is False

