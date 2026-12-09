import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_grade_boundaries_from_spec(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_grade_rejects_scores_outside_spec(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_rejects_empty_score_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa", "credits", "expected"),
    [(3.8, 15, 100), (3.4, 12, 70), (3.0, 0, 50), (2.99, 30, 0)],
)
def test_scholarship_tier_boundaries(gpa, credits, expected):
    assert calc.scholarship(gpa, credits, False) == expected


@pytest.mark.parametrize(("gpa", "credits"), [(-0.1, 12), (4.1, 15), (3.5, -1)])
def test_scholarship_rejects_invalid_inputs(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
    ],
)
def test_total_score_valid_boundaries(values, expected):
    assert calc.total_score(*values) == expected


@pytest.mark.parametrize(
    "values",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 41, 0, 0, 0),
        (0, 51, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_values_outside_spec(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)
