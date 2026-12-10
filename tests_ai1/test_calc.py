"""AI 1 (Claude Opus 5.5) — calc.py-ийн pytest тестүүд.

Хүлээгдэж буй утга бүрийг calc.py-ийн толгойн СПЕЦИФИКАЦИАС гаргасан (кодоос биш).
Prompt: prompts/ai1.md
"""
import pytest

import calc

# Код спекийг зөрчсөн (AI алдаа олсон) тестүүд — устгахгүй, тэмдэглэнэ. calc.py-г засахгүй.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="НУУГДСАН АЛДАА: total_score lab > 50 шалгадаг, спек 0-40",
)

# --- letter_grade -----------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# --- gpa --------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([95, 85, 75, 65, 55], 2.0),   # (4+3+2+1+0)/5
        ([90, 80], 3.5),
        ([59.99, 60], 0.5),
    ],
)
def test_gpa_average_of_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# --- scholarship ------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (4.0, 15, 100), (3.8, 15, 100),
        (3.8, 14, 70),                    # 100-д кредит хүрэхгүй, 70-ын нөхцөл хангана
        (3.79, 15, 70), (3.4, 12, 70),
        (3.4, 11, 50), (3.39, 12, 50), (3.0, 0, 50),
        (2.99, 30, 0), (0, 0, 0),
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize("gpa_val, credits", [(4.0, 20), (3.5, 12), (3.0, 0)])
def test_scholarship_violation_gives_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize("gpa_val, credits", [(-0.01, 10), (4.01, 10), (3.0, -1)])
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# --- total_score ------------------------------------------------------------

@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((8, 35, 7, 9, 21), 80),
        ((9.5, 38.5, 10, 0, 29.5), 87.5),
    ],
)
def test_total_score_valid(args, expected):
    assert calc.total_score(*args) == pytest.approx(expected)


# Талбар бүрийн заагаас яг гадна талын утга: (att, lab, quiz1, quiz2, exam)
@pytest.mark.parametrize(
    "args",
    [
        pytest.param((-1, 0, 0, 0, 0), id="att-low"),
        pytest.param((11, 0, 0, 0, 0), id="att-high"),
        pytest.param((0, -1, 0, 0, 0), id="lab-low"),
        pytest.param((0, 41, 0, 0, 0), id="lab-high", marks=LAB_BUG),
        pytest.param((0, 0, -1, 0, 0), id="quiz1-low"),
        pytest.param((0, 0, 11, 0, 0), id="quiz1-high"),
        pytest.param((0, 0, 0, -1, 0), id="quiz2-low"),
        pytest.param((0, 0, 0, 11, 0), id="quiz2-high"),
        pytest.param((0, 0, 0, 0, -1), id="exam-low"),
        pytest.param((0, 0, 0, 0, 31), id="exam-high"),
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@LAB_BUG
def test_total_score_never_exceeds_100():
    # Спек: «Буцаах утга ҮРГЭЛЖ 0-100». Хамгийн их оролт + lab-ийг 50 болговол хүчингүй.
    with pytest.raises(ValueError):
        calc.total_score(10, 50, 10, 10, 30)


# --- Давталт 1 (Prompt 2): хамралт 100 % байсан тул дутуу ЗААГ утгуудыг нөхөв -----

# Мужийн дотор талын яг заагийн утгууд хүлээн авагдах ёстой (≤ биш < гэж бичсэн алдааг барина)
@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((10, 0, 0, 0, 0), 10, id="att=10"),
        pytest.param((0, 40, 0, 0, 0), 40, id="lab=40"),
        pytest.param((0, 0, 10, 0, 0), 10, id="quiz1=10"),
        pytest.param((0, 0, 0, 10, 0), 10, id="quiz2=10"),
        pytest.param((0, 0, 0, 0, 30), 30, id="exam=30"),
    ],
)
def test_total_score_upper_bounds_accepted(args, expected):
    assert calc.total_score(*args) == expected


# Заагаас бутархай хэмжээгээр давсан утга (бүхэл тоо биш оноо)
@pytest.mark.parametrize(
    "args",
    [
        pytest.param((10.01, 0, 0, 0, 0), id="att=10.01"),
        pytest.param((0, 40.01, 0, 0, 0), id="lab=40.01", marks=LAB_BUG),
        pytest.param((0, 0, 0, 0, 30.01), id="exam=30.01"),
        pytest.param((0, -0.01, 0, 0, 0), id="lab=-0.01"),
    ],
)
def test_total_score_fractional_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# gpa: жагсаалтын аль нэг оноо 0–100-аас гадуур бол letter_grade-ийн ValueError дамжина
@pytest.mark.parametrize("scores", [[95, -1], [101], [50, 100.5, 70]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# scholarship: мужийн зааг (gpa 0 ба 4, credits 0) хүчинтэй
@pytest.mark.parametrize(
    "gpa_val, credits, expected", [(0, 0, 0), (4, 0, 50), (4, 15, 100)]
)
def test_scholarship_boundary_inputs_accepted(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected
