#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_6 = calc_.scholarship(
        gpa_val=True, credits=True, has_violation=calc_.letter_grade
    )
    assert var_6 == 0


def test_1():
    var_5 = calc_.letter_grade(score=3.0)
    assert var_5 == "F"


def test_2():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-1036.46, has_violation=False)


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_4():
    var_6 = calc_.gpa(scores={False})
    assert var_6 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_5():
    var_11 = 7
    var_29 = calc_.total_score(
        att=var_11, lab=var_11, quiz1=False, quiz2=var_11, exam=var_11
    )
    assert var_29 == 28
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_11,
            credits={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': False
            },
            has_violation=-1367.42,
        )


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xa4\x88\xe6\xd1w\x1b\x15.\xbb\x1b\xea\xf5\xece\xc4")


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores={-3993.52, True, True})


def test_8():
    var_5 = calc_.letter_grade(score=46.19)
    assert var_5 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-723, credits=("Jo:8'5mt",), has_violation=var_5)


def test_9():
    var_5 = calc_.letter_grade(score=84)
    assert var_5 == "B"


def test_10():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    var_12 = calc_.total_score(
        att=var_11, lab=var_11, quiz1=False, quiz2=var_11, exam=var_11
    )
    assert var_12 == 0


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2936.87,
            lab=float,
            quiz1="Лаб 0-40 хоорондDADDDC",
            quiz2=[],
            exam=complex(171.66, -2102.4),
        )


def test_12():
    var_6 = calc_.scholarship(
        gpa_val=True, credits=True, has_violation=calc_.letter_grade
    )
    assert var_6 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2275.26, lab=var_6, quiz1=-3216.6, quiz2=None, exam=var_6
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(90, -302))


def test_14():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    var_12 = calc_.total_score(
        att=var_11, lab=var_11, quiz1=False, quiz2=var_11, exam=var_11
    )
    assert var_12 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_11, lab=-614.79, quiz1=var_11, quiz2=[], exam=var_11)


def test_15():
    var_11 = calc_.scholarship(gpa_val=3.0, credits=695.69, has_violation=set())
    assert var_11 == 50


def test_16():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    var_13 = calc_.scholarship(gpa_val=var_11, credits=var_11, has_violation=var_11)
    assert var_13 == 0


def test_17():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_11, lab=594, quiz1=[var_11, var_11], quiz2=str, exam=var_11
        )


def test_18():
    var_26 = calc_.letter_grade(score=68.13)
    assert var_26 == "D"


def test_19():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_11, lab=False, quiz1=var_11, quiz2=var_11, exam=-2194)


def test_20():
    var_11 = calc_.scholarship(gpa_val=3.0, credits=695.69, has_violation=set())
    assert var_11 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=var_11,
            quiz1=var_11,
            quiz2=var_11,
            exam="A,D,Лаб 0-40 хооронд",
        )


@pytest.mark.xfail(strict=True)
def test_21():
    var_43 = calc_.letter_grade(score=70)
    assert var_43 == "C"
    var_52 = tuple
    var_53 = lambda *args, **kwargs: "&Wy0}Qu(%)t!nB"
    calc_.total_score(
        att=b"\xad\xb9\xb3q\x13\xe8\x86\xda\x99\xa8z\xe7<",
        lab=-2270,
        quiz1=var_52,
        quiz2=var_43,
        exam=var_53,
    )


def test_22():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=var_11, quiz1=-2259.13, quiz2=var_11, exam=var_11)


def test_23():
    var_11 = 7
    var_29 = calc_.total_score(
        att=var_11, lab=var_11, quiz1=False, quiz2=var_11, exam=var_11
    )
    assert var_29 == 28
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_11, lab=var_29, quiz1=var_11, quiz2=var_29, exam=var_29
        )


def test_24():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    var_42 = calc_.total_score(
        att=False, lab=var_11, quiz1=var_11, quiz2=var_11, exam=3.8
    )
    assert var_42 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_45 = calc_.scholarship(gpa_val=var_42, credits=var_11, has_violation=set())
    assert var_45 == 50


def test_25():
    var_11 = 10
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_11,
            lab=var_11,
            quiz1=var_11,
            quiz2=-1019.19,
            exam=(False, True, True),
        )


def test_26():
    var_11 = 10
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_11, lab=var_11, quiz1=var_11, quiz2=var_11, exam=746.58
        )


def test_27():
    var_11 = calc_.scholarship(gpa_val=False, credits=True, has_violation={561.91})
    assert var_11 == 0
    var_42 = calc_.total_score(
        att=False, lab=var_11, quiz1=var_11, quiz2=var_11, exam=3.8
    )
    assert var_42 == pytest.approx(3.8, abs=0.01, rel=0.01)
    var_46 = calc_.scholarship(gpa_val=var_42, credits=var_42, has_violation=[])
    assert var_46 == 50
    var_63 = calc_.scholarship(gpa_val=var_42, credits=332.54, has_violation=None)
    assert var_63 == 100
