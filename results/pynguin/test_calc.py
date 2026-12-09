#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


@pytest.mark.xfail(strict=True)
def test_0():
    calc_.gpa(scores="Шалгалт 0-30 хооронд")


def test_1():
    var_31 = calc_.letter_grade(score=True)
    assert var_31 == "F"


def test_2():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-738)


def test_3():
    var_34 = True
    var_52 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation=None)
    assert var_52 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_52)


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"z\xeaH\xc4e\xeaSf\xc5")


def test_5():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=73,
            quiz1=calc_.gpa,
            quiz2=True,
            exam=complex(2397.20967, -941.20852),
        )


def test_6():
    var_12 = -1342.54
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_12, lab=var_12, quiz1=var_12, quiz2=var_12, exam=var_12
        )


def test_7():
    var_34 = float
    var_36 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_34)
    assert var_36 == 0
    var_31 = calc_.letter_grade(score=True)
    assert var_31 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1580.74,
            lab=var_36,
            quiz1=var_34,
            quiz2=complex(-1160.25297, -396.95),
            exam=var_36,
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b",M\xcc\xb3&[Z\x13\xfe\xaf\xdd\xc2H\xc3R\xec")


def test_9():
    var_34 = int
    var_36 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_34)
    assert var_36 == 0


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1056.76, credits=[], has_violation=[])


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"YZ\xab\x8fJ\x08:[\xe27{\x85|\xa6$\x10\x1e\x94")


def test_12():
    var_34 = False
    var_120 = calc_.scholarship(gpa_val=var_34, credits=856, has_violation=var_34)
    assert var_120 == 0
    var_122 = calc_.total_score(
        att=var_34, lab=var_34, quiz1=var_34, quiz2=var_34, exam=var_34
    )
    assert var_122 == 0
    var_123 = calc_.letter_grade(score=80)
    assert var_123 == "B"


def test_13():
    var_38 = set
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-557.42, credits=var_38, has_violation=False)


def test_14():
    var_34 = list
    var_36 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_34)
    assert var_36 == 0
    var_31 = calc_.letter_grade(score=True)
    assert var_31 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_36, lab=-1, quiz1=var_31, quiz2=None, exam=b"\x95\rp\xa1\x934\xff"
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-4525, has_violation=1979.84)


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"R&#$>\xd9\x84\x13_\xf1\xf0\x1e\xc5\xbaH>,")


def test_17():
    var_34 = False
    var_95 = calc_.total_score(
        att=var_34, lab=var_34, quiz1=var_34, quiz2=var_34, exam=var_34
    )
    assert var_95 == 0


def test_18():
    var_34 = {}
    var_44 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_34)
    assert var_44 == 0


@pytest.mark.xfail(strict=True)
def test_19():
    var_44 = calc_.gpa(scores=(True, False))
    assert var_44 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.gpa(scores="B,Шалгалт 0-30 хооронд")


def test_20():
    var_34 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34,
            lab=var_34,
            quiz1=-107,
            quiz2={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 126,
                "C": var_34,
                "Шалгалт 0-30 хооронд": var_34,
            },
            exam=False,
        )


def test_21():
    var_34 = False
    var_45 = calc_.scholarship(gpa_val=False, credits=False, has_violation=var_34)
    assert var_45 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34,
            lab=var_45,
            quiz1=2795,
            quiz2=var_45,
            exam=b"\x9a\xb1p\xe4\x9d\xe8\xae\xdew\xf7A\x89\x9c",
        )


def test_22():
    var_34 = True
    var_80 = calc_.scholarship(gpa_val=var_34, credits=856, has_violation=var_34)
    assert var_80 == 0
    var_81 = calc_.scholarship(gpa_val=var_80, credits=var_80, has_violation=None)
    assert var_81 == 0
    var_82 = calc_.total_score(
        att=var_81, lab=var_34, quiz1=False, quiz2=var_81, exam=var_34
    )
    assert var_82 == 2
    var_83 = calc_.scholarship(gpa_val=True, credits=var_82, has_violation=None)
    var_84 = calc_.scholarship(gpa_val=var_82, credits=var_83, has_violation=var_83)
    assert var_84 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_80, lab=var_83, quiz1=True, quiz2=3937, exam=())


def test_23():
    var_34 = False
    var_80 = calc_.scholarship(gpa_val=var_34, credits=var_34, has_violation=set())
    assert var_80 == 0
    var_81 = 590.05
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34, lab=var_80, quiz1=var_80, quiz2=var_34, exam=var_81
        )


def test_24():
    var_34 = False
    var_120 = calc_.scholarship(gpa_val=3.8, credits=var_34, has_violation=var_34)
    assert var_120 == 50


def test_25():
    var_34 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_34,
            lab=var_34,
            quiz1=var_34,
            quiz2=-1040.7,
            exam={var_34, var_34, var_34},
        )


def test_26():
    var_34 = False
    var_122 = calc_.scholarship(gpa_val=4, credits=565.24, has_violation=var_34)
    assert var_122 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_122, lab=var_34, quiz1=False, quiz2=var_122, exam=var_34
        )
