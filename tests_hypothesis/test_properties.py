import pytest
from hypothesis import given, strategies as st

import calc


valid_scores = st.lists(st.integers(min_value=0, max_value=100), min_size=1, max_size=20)
valid_gpa = st.floats(min_value=0, max_value=4)


@given(score=st.floats(min_value=0, max_value=100))
def test_letter_grade_returns_known_grade(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(scores=valid_scores)
def test_gpa_is_between_zero_and_four(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=valid_scores)
def test_gpa_is_invariant_under_reversal(scores):
    assert calc.gpa(scores) == calc.gpa(scores[::-1])


@given(
    first_gpa=valid_gpa,
    second_gpa=valid_gpa,
    credits=st.integers(min_value=0, max_value=30),
    has_violation=st.booleans(),
)
def test_scholarship_does_not_decrease_as_gpa_rises(
    first_gpa, second_gpa, credits, has_violation
):
    lower_gpa, higher_gpa = sorted((first_gpa, second_gpa))
    assert calc.scholarship(lower_gpa, credits, has_violation) <= calc.scholarship(
        higher_gpa, credits, has_violation
    )


@given(
    att=st.integers(min_value=0, max_value=10),
    lab=st.integers(min_value=0, max_value=40),
    quiz1=st.integers(min_value=0, max_value=10),
    quiz2=st.integers(min_value=0, max_value=10),
    exam=st.integers(min_value=0, max_value=30),
)
def test_total_score_stays_between_zero_and_one_hundred(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_enforces_the_lab_score_range(lab):
    if 0 <= lab <= 40:
        assert calc.total_score(0, lab, 0, 0, 0) == lab
    else:
        with pytest.raises(ValueError):
            calc.total_score(0, lab, 0, 0, 0)
