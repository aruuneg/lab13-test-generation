import pytest

from calc import letter_grade, gpa, scholarship, total_score


@pytest.mark.parametrize(
    "score, expected",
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
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 100.01, 101, 150])
def test_letter_grade_invalid_scores_raise_value_error(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_gpa_all_a_grades():
    assert gpa([90, 95, 100]) == 4.0


def test_gpa_all_f_grades():
    assert gpa([0, 30, 59]) == 0.0


def test_gpa_mixed_grades():
    assert gpa([95, 85, 75, 65, 50]) == 2.0


def test_gpa_single_grade():
    assert gpa([90]) == 4.0


def test_gpa_empty_list_raises_value_error():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [50, 120]])
def test_gpa_invalid_scores_raise_value_error(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.4, 11, 50),
        (3.0, 12, 50),
        (2.99, 15, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, expected):
    assert scholarship(gpa_val, credits, False) == expected


def test_scholarship_with_violation_returns_zero():
    assert scholarship(4.0, 20, True) == 0


def test_scholarship_violation_overrides_eligibility():
    assert scholarship(3.8, 15, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 15),
        (4.01, 15),
        (-1, 12),
        (3.5, -1),
    ],
)
def test_scholarship_invalid_inputs_raise_value_error(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


def test_scholarship_zero_gpa_and_zero_credits():
    assert scholarship(0, 0, False) == 0


def test_total_score_normal_case():
    assert total_score(8, 35, 9, 8, 25) == 85


def test_total_score_maximum():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_boundary_maximums():
    result = total_score(
        att=10,
        lab=40,
        quiz1=10,
        quiz2=10,
        exam=30,
    )
    assert result == 100


def test_total_score_all_boundary_minimums():
    result = total_score(
        att=0,
        lab=0,
        quiz1=0,
        quiz2=0,
        exam=0,
    )
    assert result == 0


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (10, 40, 10, 10, 30, 100),
        (0, 0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_component_combinations(
    att, lab, quiz1, quiz2, exam, expected
):
    assert total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        (5, 41, 5, 5, 15),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs_raise_value_error(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 20, 5, 5, 15),
        (10, 20, 5, 5, 15),
        (5, 0, 5, 5, 15),
        (5, 40, 5, 5, 15),
        (5, 20, 0, 5, 15),
        (5, 20, 10, 5, 15),
        (5, 20, 5, 0, 15),
        (5, 20, 5, 10, 15),
        (5, 20, 5, 5, 0),
        (5, 20, 5, 5, 30),
    ],
)
def test_total_score_valid_component_boundaries(
    att, lab, quiz1, quiz2, exam
):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
