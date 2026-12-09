import calc


def test_representative_letter_grades():
    assert calc.letter_grade(95) == "A"
    assert calc.letter_grade(68) == "D"


def test_gpa_uses_grade_points():
    assert calc.gpa([95, 85]) == 3.5


def test_top_scholarship_tier():
    assert calc.scholarship(3.9, 15, False) == 100


def test_violation_overrides_scholarship():
    assert calc.scholarship(4.0, 20, True) == 0
