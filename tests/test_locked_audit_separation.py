from pathlib import Path

from phase2_utils import load_manifest, load_rows


def test_locked_and_audit_outputs_are_separate():
    locked = load_manifest("locked_corruption")
    audit = load_manifest("audit_corruption")
    assert locked["mode"] == "locked"
    assert audit["mode"] == "audit"
    assert locked["split"] == "locked_benchmark"
    assert audit["split"] == "audit_benchmark"
    assert set(locked["outputs"].values()).isdisjoint(set(audit["outputs"].values()))
    for path in locked["outputs"].values():
        assert "locked_corruption" in str(Path(path))
    for path in audit["outputs"].values():
        assert "audit_corruption" in str(Path(path))


def test_rows_keep_single_split_label_per_matrix():
    for name, split_label in [
        ("locked_clean", "locked"),
        ("audit_clean", "audit"),
        ("locked_corruption", "locked"),
        ("audit_corruption", "audit"),
    ]:
        rows = load_rows(name)
        assert {row["split_label"] for row in rows} == {split_label}

