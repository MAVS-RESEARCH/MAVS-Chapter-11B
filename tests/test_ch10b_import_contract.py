from pathlib import Path

from mavs_ch11b.adapters.ch10b_source import locate_ch10b_root
from mavs_ch11b.verification.import_audit import build_import_audit


def test_ch10b_import_contract_passes():
    root = locate_ch10b_root(Path("configs/ch10b_import/source.yaml"))
    result = build_import_audit(root, Path("configs/ch10b_import/source.yaml"))
    assert result.passed is True
    assert result.verification_status == "pass"
    assert result.artifact_inventory_total >= 500
    assert result.artifact_inventory_mismatches == []
    assert result.artifact_inventory_missing == []
    assert result.required_files_missing == []
    assert result.trace_sample_summary["missing_required_fields"] == []

