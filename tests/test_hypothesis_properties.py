import pytest
from hypothesis import given, strategies as st

import calc


VALID_SCORE = st.floats(
    min_value=0.0,
    max_value=100.0,
    allow_nan=False,
    allow_infinity=False,
)


@given(score=VALID_SCORE)
def test_letter_grade_matches_documented_intervals(score):
    expected = (
        "A"
        if score >= 90
        else "B"
        if score >= 80
        else "C"
        if score >= 70
        else "D"
        if score >= 60
        else "F"
    )
    assert calc.letter_grade(score) == expected


@given(scores=st.lists(VALID_SCORE, min_size=2, max_size=2))
def test_letter_grade_is_monotonic(scores):
    low, high = sorted(scores)
    grade_order = {"A": 0, "B": 1, "C": 2, "D": 3, "F": 4}
    assert grade_order[calc.letter_grade(low)] >= grade_order[calc.letter_grade(high)]


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_is_within_documented_bounds(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(VALID_SCORE, min_size=1, max_size=20))
def test_gpa_is_invariant_under_reversing_scores(scores):
    assert calc.gpa(scores) == calc.gpa(list(reversed(scores)))


@given(
    gpa=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=30),
)
def test_scholarship_violation_always_removes_award(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@st.composite
def nondecreasing_eligibility(draw):
    gpa_low = draw(st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False))
    gpa_high = draw(
        st.floats(min_value=gpa_low, max_value=4, allow_nan=False, allow_infinity=False)
    )
    credits_low = draw(st.integers(min_value=0, max_value=30))
    credits_high = draw(st.integers(min_value=credits_low, max_value=30))
    return gpa_low, gpa_high, credits_low, credits_high


@given(values=nondecreasing_eligibility())
def test_scholarship_does_not_decrease_when_eligibility_improves(values):
    gpa_low, gpa_high, credits_low, credits_high = values
    before = calc.scholarship(gpa_low, credits_low, False)
    after = calc.scholarship(gpa_high, credits_high, False)
    assert after >= before


@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_is_the_sum_for_documented_valid_inputs(att, lab, quiz1, quiz2, exam):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == att + lab + quiz1 + quiz2 + exam


@given(lab=st.integers(min_value=0, max_value=50))
def test_total_score_never_exceeds_100_with_overwide_lab_generator(lab):
    assert calc.total_score(10, lab, 10, 10, 30) <= 100


@pytest.mark.parametrize(
    "values",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 41, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_out_of_range_components(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)
