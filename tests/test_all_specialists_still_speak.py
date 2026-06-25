from phase2_utils import load_rows


def test_all_ablation_rows_preserve_specialist_composition():
    expected_ids = "random_forest|gradient_boosted_trees|mlp"
    for name in ["locked_clean", "audit_clean", "locked_corruption", "audit_corruption"]:
        rows = [row for row in load_rows(name) if row["row_type"] == "ablation"]
        assert rows
        assert {row["specialist_ids"] for row in rows} == {expected_ids}
        assert {row["specialist_count"] for row in rows} == {"3"}
        assert {row["specialist_composition_id"] for row in rows} == {expected_ids}

