from pathlib import Path

from mavs_ch11b.verification.import_audit import detect_training_artifacts


def test_phase1_creates_no_local_training_artifacts():
    findings = detect_training_artifacts(Path("."))
    assert findings == []

def test_phase1_scripts_do_not_contain_training_entrypoints():
    forbidden_terms = ["fit(", ".fit(", "train_model", "Trainer(", "GridSearchCV", "RandomizedSearchCV"]
    findings = []
    for path in list(Path("scripts").glob("*.py")) + list(Path("src").rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        for term in forbidden_terms:
            if term in text:
                findings.append(f"{path}:{term}")
    assert findings == []

