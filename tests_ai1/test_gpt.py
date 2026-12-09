"""calc.py модулийн спецификацид суурилсан pytest тестүүд."""

import pytest

from calc import letter_grade, gpa, scholarship, total_score


_LAB_LIMIT_XFAIL = pytest.mark.xfail(
    reason="total_score нь 40-өөс их лабораторийн оноог хүлээн авч байна",
    raises=pytest.fail.Exception,
    strict=True,
)


# ============================================================
# 1. letter_grade
# ============================================================

@pytest.mark.parametrize(
    "score, expected",
    [
        # Ердийн оролтууд
        (95, "A"),
        (85, "B"),
        (75, "C"),
        (65, "D"),
        (35, "F"),

        # Доод болон дээд зааг утгууд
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
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-100, -1, -0.01, 100.01, 101, 200],
)
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ============================================================
# 2. gpa
# ============================================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        # Нэг дүнтэй жагсаалт
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),

        # Ижил дүнтэй жагсаалт
        ([90, 95, 100], 4.0),
        ([0, 30, 59.99], 0.0),

        # Холимог дүнтэй жагсаалт
        ([95, 85, 75, 65, 50], 2.0),
        ([95, 85], 3.5),
        ([95, 75, 65], 7 / 3),
        ([90, 100, 80, 60], 3.0),
        ([100, 0], 2.0),

        # Дүнгийн зааг утгууд
        ([0, 60, 70, 80, 90], 2.0),
        ([59.99, 69.99, 79.99, 89.99, 100], 2.0),
    ],
)
def test_gpa_valid(scores, expected):
    result = gpa(scores)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 4


@pytest.mark.parametrize(
    "scores",
    [
        [],                 # Хоосон жагсаалт
        [-1],               # Доод хязгаараас бага
        [101],              # Дээд хязгаараас их
        [-0.01],
        [100.01],
        [90, -1, 80],       # Холимог хүчингүй оролт
        [90, 80, 101],
        [-1, 90, 80],
    ],
)
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ============================================================
# 3. scholarship
# ============================================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # Ердийн тохиолдлууд
        (3.9, 18, 100),
        (3.5, 14, 70),
        (3.2, 10, 50),
        (2.5, 15, 0),

        # GPA-ийн доод болон дээд хязгаар
        (0.0, 0, 0),
        (0.0, 15, 0),
        (4.0, 15, 100),

        # 100 хувийн тэтгэлгийн зааг
        (3.79, 15, 70),
        (3.8, 15, 100),
        (3.81, 15, 100),
        (3.8, 14, 70),
        (3.8, 16, 100),

        # 70 хувийн тэтгэлгийн зааг
        (3.39, 12, 50),
        (3.4, 12, 70),
        (3.41, 12, 70),
        (3.4, 11, 50),
        (3.4, 13, 70),

        # 50 хувийн тэтгэлгийн зааг
        (2.99, 15, 0),
        (3.0, 15, 50),
        (3.01, 15, 50),

        # Кредитийн доод хязгаар
        (2.99, 0, 0),
        (3.0, 0, 50),
        (3.4, 0, 50),
        (3.8, 0, 50),
        (4.0, 0, 50),

        # Дээд шатны кредитийн шаардлага хангаагүй
        (4.0, 14, 70),
        (4.0, 12, 70),
        (4.0, 11, 50),

        # Кредитийн дээд хязгаар спецификацид байхгүй
        (4.0, 100, 100),
    ],
)
def test_scholarship_without_violation(
    gpa_val, credits, expected
):
    assert scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (4.0, 20),
        (3.8, 15),
        (3.4, 12),
        (3.0, 10),
        (2.5, 15),
        (0.0, 0),
    ],
)
def test_scholarship_with_violation(gpa_val, credits):
    # Зөрчилтэй бол тэтгэлэг олгохгүй.
    assert scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("has_violation", [False, True])
@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-1.0, 15),
        (-0.01, 15),
        (4.01, 15),
        (5.0, 15),
        (3.5, -1),
        (3.5, -10),
        (-1.0, -1),
        (5.0, -1),
    ],
)
def test_scholarship_invalid(
    gpa_val, credits, has_violation
):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# ============================================================
# 4. total_score
# ============================================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        # Ердийн оролтууд
        (8, 35, 7, 9, 25, 84),
        (5, 20, 5, 5, 15, 50),
        (9, 38, 8, 7, 28, 90),

        # Нийт онооны доод, дээд хязгаар
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),

        # Бүрэлдэхүүн тус бүрийн дээд хязгаар
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),

        # Дээд хязгаарт ойр утгууд
        (9, 40, 10, 10, 30, 99),
        (10, 39, 10, 10, 30, 99),
        (10, 40, 9, 10, 30, 99),
        (10, 40, 10, 9, 30, 99),
        (10, 40, 10, 10, 29, 99),

        # Бутархай оноотой хүчинтэй оролт
        (7.5, 35.5, 8.5, 9.5, 25.5, 86.5),
        (0.1, 0.2, 0.3, 0.4, 0.5, 1.5),
    ],
)
def test_total_score_valid(
    att, lab, quiz1, quiz2, exam, expected
):
    result = total_score(att, lab, quiz1, quiz2, exam)

    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        # Ирц: 0-10
        (-1, 20, 5, 5, 15),
        (-0.01, 20, 5, 5, 15),
        (10.01, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),

        # Лаборатори: 0-40
        (5, -1, 5, 5, 15),
        (5, -0.01, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=_LAB_LIMIT_XFAIL),
        pytest.param(5, 41, 5, 5, 15, marks=_LAB_LIMIT_XFAIL),
        pytest.param(5, 45, 5, 5, 15, marks=_LAB_LIMIT_XFAIL),
        pytest.param(5, 50, 5, 5, 15, marks=_LAB_LIMIT_XFAIL),
        (5, 51, 5, 5, 15),

        # Сорил 1: 0-10
        (5, 20, -1, 5, 15),
        (5, 20, -0.01, 5, 15),
        (5, 20, 10.01, 5, 15),
        (5, 20, 11, 5, 15),

        # Сорил 2: 0-10
        (5, 20, 5, -1, 15),
        (5, 20, 5, -0.01, 15),
        (5, 20, 5, 10.01, 15),
        (5, 20, 5, 11, 15),

        # Шалгалт: 0-30
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, -0.01),
        (5, 20, 5, 5, 30.01),
        (5, 20, 5, 5, 31),

        # Нийт оноо 100-аас давах хүчингүй оролт
        pytest.param(10, 41, 10, 10, 30, marks=_LAB_LIMIT_XFAIL),
        pytest.param(10, 50, 10, 10, 30, marks=_LAB_LIMIT_XFAIL),

        # Олон бүрэлдэхүүн зэрэг хүчингүй байх
        (-1, 41, 11, -1, 31),
    ],
)
def test_total_score_invalid(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)


def test_total_score_below_lab_limit_with_other_components_at_maximum():
    assert total_score(10, 39.99, 10, 10, 30) == pytest.approx(99.99)


@_LAB_LIMIT_XFAIL
def test_total_score_above_lab_limit_with_other_components_at_maximum():
    with pytest.raises(ValueError):
        total_score(10, 40.01, 10, 10, 30)
