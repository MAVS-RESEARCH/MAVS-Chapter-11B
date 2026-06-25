from phase2_utils import CONTROL_IDS, REQUIRED_ABLATIONS, assert_manifest_hashes, load_manifest, load_rows


def test_clean_matrices_are_complete():
    for name, mode, split in [
        ("locked_clean", "locked", "locked_benchmark"),
        ("audit_clean", "audit", "audit_benchmark"),
    ]:
        manifest = load_manifest(name)
        rows = load_rows(name)
        assert manifest["phase"] == "phase2"
        assert manifest["matrix_kind"] == "clean"
        assert manifest["mode"] == mode
        assert manifest["split"] == split
        assert manifest["row_count"] == len(rows) == 3600
        assert manifest["trace_index_rows"] == 3600
        assert manifest["run_manifest_records"] == 3600
        assert set(manifest["coverage"]["corruption_levels"]) == {"0.0"}
        assert REQUIRED_ABLATIONS <= set(manifest["coverage"]["ablation_ids"])
        assert CONTROL_IDS <= set(manifest["coverage"]["ablation_ids"])
        assert_manifest_hashes(manifest)

