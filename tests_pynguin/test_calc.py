#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"e\x9d\xcbo\x14\x84m9~\xa7q\xeb\xbay\xb6\x89E")


def test_1():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-2353.36)


def test_2():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_30 == 0
    var_31 = calc_.total_score(
        att=var_30, lab=True, quiz1=var_30, quiz2=var_0, exam=var_30
    )
    assert var_31 == 1
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_30)


def test_3():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0


def test_4():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=891.53, credits=[], has_violation=calc_.scholarship)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"a\x0f;G\xbf\xd2\x82\xde")


@pytest.mark.xfail(strict=True)
def test_6():
    var_1 = calc_.gpa(scores=[3.8, 1])
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.letter_grade(score=True)
    calc_.letter_grade(score={-1516.81, True, 182})


def test_7():
    var_38 = True
    var_47 = calc_.total_score(
        att=var_38, lab=var_38, quiz1=var_38, quiz2=var_38, exam=var_38
    )
    assert var_47 == 5


def test_8():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1, has_violation=[])
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=3.0, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_9():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1, has_violation=[])
    assert var_0 == 50
    var_51 = lambda *args, **kwargs: 781
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2095.55, lab={"Буруу оролт"}, quiz1=[True], quiz2=4, exam=var_51
        )


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1385.45, credits=None, has_violation=1)


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False,
            lab=-2314,
            quiz1=367.43,
            quiz2="ynNBon.[*uyrZ8*n",
            exam=lambda *args, **kwargs: -2296,
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=True, quiz1=-2565, quiz2="HDz7C+T", exam=None)


def test_13():
    var_38 = calc_.scholarship(gpa_val=True, credits=2203.34, has_violation=())
    assert var_38 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True, credits=-78.05, has_violation=b"~D\xe2\xd0usf\x98\xd8"
        )


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x11Ya?8\xb5\xa5\x18Y\x14L)4\x1c\xb4\xca\xd6\x90")


def test_16():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=var_0, credits=True, has_violation=None)
    assert var_30 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=3222, quiz1=object, quiz2=var_0, exam=float)


def test_17():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=var_0, credits=True, has_violation=None)
    assert var_30 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_30, quiz1=var_0, quiz2=-2940.94, exam=())


def test_18():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1, has_violation=[])
    assert var_0 == 50


def test_19():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1, has_violation=[])
    assert var_0 == 50
    var_51 = lambda *args, **kwargs: 781
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_0, quiz1=var_0, quiz2=True, exam=var_51)


def test_20():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=var_0, credits=True, has_violation=None)
    assert var_30 == 0
    var_31 = calc_.total_score(
        att=var_30, lab=True, quiz1=var_30, quiz2=var_0, exam=var_30
    )
    assert var_31 == 1
    var_38 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=var_38, quiz1=var_30, quiz2=var_38, exam=6333)


def test_21():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=var_0, credits=True, has_violation=None)
    assert var_30 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_30, lab=var_0, quiz1=var_30, quiz2=1692.55, exam=False
        )


def test_22():
    var_0 = calc_.scholarship(gpa_val=True, credits=3, has_violation=1092)
    assert var_0 == 0
    var_30 = calc_.scholarship(gpa_val=True, credits=var_0, has_violation=var_0)
    assert var_30 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_30, lab=True, quiz1=var_0, quiz2=var_0, exam=-1467.79)


def test_23():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=539.6, has_violation=set())
    assert var_0 == 70
