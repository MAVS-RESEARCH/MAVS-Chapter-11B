from pathlib import Path

from mavs_ch11b.ablations.registry import load_registry_file, validate_registry_payload
from mavs_ch11b.ablations.spec import GOVERNANCE_FIELDS, IMMUTABLE_FIELDS
from mavs_ch11b.ablations.transforms import apply_governance_transform
from phase2_utils import load_rows


def _state():
    return {
        "input_features": "immutable_features_hash",
        "labels": "immutable_labels_hash",
        "train_split": "immutable_train_hash",
        "test_split": "immutable_test_hash",
        "specialist_scores": "immutable_scores_hash",
        "specialist_checkpoints": "immutable_checkpoint_hash",
        "corruption_definitions": "immutable_corruption_hash",
        "metric_definitions": "immutable_metric_hash",
        "random_seeds": "immutable_seed_hash",
        "z": [0.2, 0.4],
        "a": 0.6,
        "w": [0.2, 0.3, 0.5],
        "m": 0.4,
        "theta": 0.7,
        "theta_0": 0.5,
        "hard_veto": True,
        "trace_persistence": True,
        "threshold_policy": "adaptive",
        "severity_lambda": 1.0,
        "mitigation_delta": 0.5,
        "veto_policy": "hard",
        "consensus_policy": "governed",
        "matched_random_severity": 0.1,
        "shuffled_theta": 0.9,
        "static_severity": 0.3,
        "static_weights": [0.25, 0.25, 0.5],
    }


def test_transform_prototypes_preserve_immutable_fields():
    payload = load_registry_file(Path("configs/ablations/ablation_registry.yaml"))
    specs = validate_registry_payload(payload)
    state = _state()
    for spec in specs:
        transformed = apply_governance_transform(state, spec)
        for field in IMMUTABLE_FIELDS:
            assert transformed[field] == state[field]
        assert set(spec.allowed_fields_changed) <= GOVERNANCE_FIELDS


def test_phase2_rows_do_not_allow_immutable_field_changes():
    rows = [row for row in load_rows("locked_corruption") if row["row_type"] == "ablation"]
    assert rows
    for row in rows:
        allowed = {field for field in row["allowed_fields_changed"].split("|") if field}
        assert not (allowed & IMMUTABLE_FIELDS)

