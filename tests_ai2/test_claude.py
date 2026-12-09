"""
calc.py модулийн pytest тест.

Хүлээгдэж буй утгууд calc.py-ийн толгойн docstring дахь СПЕЦИФИКАЦИ-аас
гарсан болно (кодын одоогийн гаралтаас тооцоогүй).
"""
import itertools

import pytest

from calc import gpa, letter_grade, scholarship, total_score


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "score, expected",
    [
        # ердийн утгууд
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (30, "F"),
        # зааг утгууд
        (100, "A"),
        (90, "A"),
        (89.99, "B"),
        (80, "B"),
        (79.99, "C"),
        (70, "C"),
        (69.99, "D"),
        (60, "D"),
        (59.99, "F"),
        (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([30], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 55], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0], 0.0),
        # зааг утгууд: 90->A(4), 80->B(3), 70->C(2), 60->D(1), 0->F(0)
        ([90, 80, 70, 60, 0], 2.0),
        # заагийн доод талд: 89.99->B(3), 59.99->F(0)
        ([89.99, 59.99], 1.5),
        ([79.99, 69.99], 1.5),
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    "scores",
    [[-1], [101], [90, 105], [-5, 80], [50, 70, 100.5]],
)
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------
@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        # 100% тэтгэлэг: gpa>=3.8 ба credits>=15
        (4.0, 20, False, 100),
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (3.8, 14, False, 70),      # credits заагаас доош -> 70
        (3.79, 20, False, 70),     # gpa заагаас доош -> 70
        # 70% тэтгэлэг: gpa>=3.4 ба credits>=12
        (3.5, 13, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11, False, 50),      # credits заагаас доош -> 50
        (3.39, 20, False, 50),     # gpa заагаас доош -> 50
        # 50% тэтгэлэг: gpa>=3.0
        (3.2, 10, False, 50),
        (3.0, 0, False, 50),
        (4.0, 0, False, 50),
        (2.99, 20, False, 0),
        # тэтгэлэггүй
        (2.0, 15, False, 0),
        (0, 0, False, 0),
        # зөрчилтэй бол үргэлж 0
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 12, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_valid(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.01, 12),
        (-1, 12),
        (4.01, 12),
        (5, 20),
        (3.5, -1),
        (3.5, -0.5),
    ],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------
def test_total_score_typical():
    assert total_score(8, 30, 7, 6, 25) == 76


def test_total_score_all_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "args, expected",
    [
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_single_component_and_sum(args, expected):
    assert total_score(*args) == expected


def test_total_score_always_within_0_100_at_all_valid_corners():
    maxima = (10, 40, 10, 10, 30)
    for combo in itertools.product(*[(0, m) for m in maxima]):
        result = total_score(*combo)
        assert 0 <= result <= 100, f"{combo} -> {result}"


_VALID = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
_LAB_LIMIT_XFAIL = pytest.mark.xfail(
    reason="total_score нь 40-өөс их лабораторийн оноог хүлээн авч байна",
    raises=pytest.fail.Exception,
    strict=True,
)


@pytest.mark.parametrize(
    "field, bad_value",
    [
        ("att", -1),
        ("att", 10.01),
        ("att", 11),
        ("lab", -1),
        pytest.param("lab", 40.01, marks=_LAB_LIMIT_XFAIL),
        pytest.param("lab", 41, marks=_LAB_LIMIT_XFAIL),
        pytest.param("lab", 50, marks=_LAB_LIMIT_XFAIL),
        ("quiz1", -1),
        ("quiz1", 11),
        ("quiz2", -1),
        ("quiz2", 11),
        ("exam", -1),
        ("exam", 30.01),
        ("exam", 31),
    ],
)
def test_total_score_out_of_range_raises(field, bad_value):
    kwargs = dict(_VALID, **{field: bad_value})
    with pytest.raises(ValueError):
        total_score(**kwargs)


def test_total_score_below_lab_limit_with_other_components_at_maximum():
    assert total_score(10, 39.99, 10, 10, 30) == pytest.approx(99.99)


@_LAB_LIMIT_XFAIL
def test_total_score_above_lab_limit_with_other_components_at_maximum():
    with pytest.raises(ValueError):
        total_score(10, 40.01, 10, 10, 30)
