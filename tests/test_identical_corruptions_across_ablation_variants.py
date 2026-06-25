from collections import defaultdict

from phase2_utils import REQUIRED_ABLATIONS, load_rows


CORRUPTION_FIELDS = [
    "corruption_family",
    "corruption_id",
    "corruption_level",
    "corruption_seed",
    "corruption_config_hash",
    "corruption_manifest_hash",
    "applied_corruption_manifest_file_sha256",
]


def test_ablation_variants_share_identical_corruption_contracts():
    rows = [row for row in load_rows("audit_corruption") if row["row_type"] == "ablation"]
    groups = defaultdict(list)
    for row in rows:
        key = (row["dataset_id"], row["corruption_id"], row["corruption_seed"])
        groups[key].append(row)
    assert groups
    for grouped_rows in groups.values():
        assert {row["ablation_id"] for row in grouped_rows} == REQUIRED_ABLATIONS
        for field in CORRUPTION_FIELDS:
            assert len({row[field] for row in grouped_rows}) == 1

