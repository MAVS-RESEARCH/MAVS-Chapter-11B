from collections import defaultdict

from phase2_utils import REQUIRED_ABLATIONS, load_rows


IMMUTABLE_INPUT_FIELDS = [
    "clean_input_bundle_hash",
    "corrupted_input_bundle_hash",
    "input_hash_clean",
    "input_hash_corrupted",
    "score_hash_clean",
    "score_hash_corrupted",
    "feature_mask_hash",
    "specialist_ids",
    "specialist_count",
]


def test_ablation_variants_share_identical_inputs_with_full_system():
    rows = [row for row in load_rows("locked_corruption") if row["row_type"] == "ablation"]
    groups = defaultdict(list)
    for row in rows:
        key = (row["dataset_id"], row["corruption_id"], row["corruption_seed"])
        groups[key].append(row)
    assert groups
    for grouped_rows in groups.values():
        assert {row["ablation_id"] for row in grouped_rows} == REQUIRED_ABLATIONS
        for field in IMMUTABLE_INPUT_FIELDS:
            assert len({row[field] for row in grouped_rows}) == 1

