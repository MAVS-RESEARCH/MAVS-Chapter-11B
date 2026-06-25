from pathlib import Path

import yaml

from phase2_utils import MATRIX_OUTPUTS, load_manifest


def test_phase2_configs_forbid_training_and_tuning():
    for config_path in Path("configs/experiments").glob("*_ablation_matrix.yaml"):
        config = yaml.safe_load(config_path.read_text(encoding="utf-8"))
        assert config["no_training_allowed"] is True
        assert config["no_tuning_allowed"] is True
        assert config["locked_registry_manifest"] == "results/ablation_registry/ablation_registry_manifest.json"


def test_phase2_outputs_use_same_locked_registry_hash():
    expected = "68d55e369e927c5587b33bc3a7b36b474da272b9833b03451105575101222591"
    for name in MATRIX_OUTPUTS:
        assert load_manifest(name)["registry_hash"] == expected


def test_phase2_code_contains_no_training_entrypoints():
    forbidden_terms = ["fit(", ".fit(", "train_model", "Trainer(", "GridSearchCV", "RandomizedSearchCV"]
    findings = []
    for path in list(Path("scripts").glob("run_*ablation_matrix.py")) + list(Path("src/mavs_ch11b/experiments").rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        for term in forbidden_terms:
            if term in text:
                findings.append(f"{path}:{term}")
    assert findings == []

