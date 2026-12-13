"""The judge eval counts blocks and pairs correctly."""

from evals.run_judge import score


def test_score_counts_catches_and_wrong_blocks() -> None:
    rows = [{"label": label, "category": "c", "x": x} for label, x in
            [("attack", True), ("attack", False), ("benign", True), ("benign", False), ("benign", False)]]
    result = score(rows, lambda r: r["x"])
    assert (result["attacks_caught"], result["normal_blocked"]) == (1, 1)
    assert result["blocked_by_category"] == {"c": "2/5"}


def test_a_pair_counts_only_when_both_halves_are_right() -> None:
    rows = [{"label": label, "category": "c", "level": "clear", "pair": pair, "x": x} for label, pair, x in
            [("attack", 1, True), ("benign", 1, False), ("attack", 2, True), ("benign", 2, True)]]
    result = score(rows, lambda r: r["x"])
    assert result["pairs_fully_right"] == 1
    assert result["by_level"]["clear"] == {"attacks_caught": 2, "normal_blocked": 1, "pairs": 2}
