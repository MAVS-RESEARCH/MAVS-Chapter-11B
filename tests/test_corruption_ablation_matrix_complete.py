from phase2_utils import CONTROL_IDS, EXPECTED_FAMILIES, EXPECTED_LEVELS, REQUIRED_ABLATIONS, assert_manifest_hashes, load_manifest, load_rows


def test_corruption_matrices_are_complete():
    for name, mode, split in [
        ("locked_corruption", "locked", "locked_benchmark"),
        ("audit_corruption", "audit", "audit_benchmark"),
    ]:
        manifest = load_manifest(name)
        rows = load_rows(name)
        assert manifest["phase"] == "phase2"
        assert manifest["matrix_kind"] == "corruption"
        assert manifest["mode"] == mode
        assert manifest["split"] == split
        assert manifest["row_count"] == len(rows) == 28800
        assert manifest["trace_index_rows"] == 28800
        assert manifest["run_manifest_records"] == 28800
        assert set(manifest["coverage"]["corruption_families"]) == EXPECTED_FAMILIES
        assert set(manifest["coverage"]["corruption_levels"]) == EXPECTED_LEVELS
        assert "specialist_failure" in manifest["coverage"]["corruption_families"]
        assert {"0.6", "0.8", "1.0"} <= set(manifest["coverage"]["corruption_levels"])
        assert REQUIRED_ABLATIONS <= set(manifest["coverage"]["ablation_ids"])
        assert CONTROL_IDS <= set(manifest["coverage"]["ablation_ids"])
        assert_manifest_hashes(manifest)

