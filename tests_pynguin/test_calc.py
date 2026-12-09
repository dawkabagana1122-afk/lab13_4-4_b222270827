#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_1():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_2():
    var_75 = calc_.letter_grade(score=3.0)
    assert var_75 == "F"


def test_3():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation=set())
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2776.17)


def test_4():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_0 == 0


def test_5():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_52 = calc_.total_score(
        att=var_5, lab=var_5, quiz1=var_5, quiz2=var_5, exam=var_5
    )
    assert var_52 == pytest.approx(5.0, abs=0.01, rel=0.01)


def test_6():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation=set())
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1450.51, credits=var_0, has_violation=var_0)


def test_7():
    var_0 = calc_.scholarship(gpa_val=4, credits=2085.81, has_violation=None)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=None)


def test_8():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=1693)


def test_9():
    var_0 = calc_.scholarship(
        gpa_val=False, credits=1740.62, has_violation=["I?QDz85", False, 3.8]
    )
    assert var_0 == 0


def test_10():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=1333.19, has_violation=set())
    assert var_0 == 100
    var_120 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2495.17, credits=var_120, has_violation=var_120)


def test_11():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-123, has_violation=calc_.total_score)


def test_12():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation=set())
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=-1179, lab=var_0, quiz1=[], quiz2=var_0, exam=var_0)


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x06X\x8f\xef*^r\x17\r\x13q")


def test_14():
    var_0 = calc_.scholarship(gpa_val=4, credits=2085.81, has_violation=None)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1={}, quiz2=var_0, exam=var_0)


def test_15():
    var_0 = calc_.scholarship(gpa_val=4, credits=2085.81, has_violation=None)
    assert var_0 == 100
    var_103 = calc_.letter_grade(score=var_0)
    assert var_103 == "A"


def test_16():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation=set())
    assert var_0 == 50
    var_129 = bytes
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-575,
            quiz1=b"\x98\x94l\xeb\x9f\x85\xc9>\xf4\xa0X\xb7L",
            quiz2=var_129,
            exam=var_129,
        )


def test_17():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=True, exam=1740.62)


def test_18():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_5, lab=var_5, quiz1=-4172.18, quiz2=var_5, exam=-1027.41
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"G8yH\xc2\xea\xcf\xe4\xc1= zp\xad\x13Am\x98\xf4")


def test_20():
    var_0 = calc_.scholarship(gpa_val=4, credits=2085.81, has_violation=None)
    assert var_0 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.8,
            lab=False,
            quiz1=var_0,
            quiz2=var_0,
            exam="Сорил 0-10 хооронд:Лаб 0-40 хооронд",
        )


def test_21():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_5, lab=var_5, quiz1=var_5, quiz2=-525.48, exam=var_5)


def test_22():
    var_0 = calc_.scholarship(gpa_val=4, credits=2085.81, has_violation=None)
    assert var_0 == 100


def test_23():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_52 = calc_.total_score(
        att=var_5, lab=var_5, quiz1=var_5, quiz2=var_5, exam=var_5
    )
    assert var_52 == pytest.approx(5.0, abs=0.01, rel=0.01)
    var_58 = calc_.total_score(
        att=True, lab=var_52, quiz1=var_5, quiz2=var_52, exam=var_5
    )
    var_62 = calc_.letter_grade(score=var_52)
    assert var_62 == "F"
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=var_58,
            quiz1=var_5,
            quiz2=var_58,
            exam={
                "Ирц 0-10 хооронд": -159.49,
                "Буруу оролт": '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n-Буруу оролт',
            },
        )


def test_24():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=False, has_violation=set())
    assert var_0 == 50


def test_25():
    var_0 = calc_.scholarship(gpa_val=True, credits=False, has_violation=set())
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-1429)


def test_26():
    var_0 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=None)
    assert var_0 == 50


def test_27():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=80, has_violation=[])
    assert var_0 == 70
