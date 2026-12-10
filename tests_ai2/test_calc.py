import pytest
import calc

# [Оюутны засвар] AI 2-ын тест кодыг спекийн зөрчлийг (lab > 50, спек 0-40) барьсан —
# устгахгүй, xfail(strict=True)-ээр тэмдэглэв. calc.py-г засахгүй.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="НУУГДСАН АЛДАА: total_score lab > 50 шалгадаг, спек 0-40",
)


# ==========================================
# 1. letter_grade() тест
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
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
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101, -0.01, 100.01])
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. gpa() тест
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
    ],
)
def test_gpa_calculation(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [80, -5],
        [90, 110],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==========================================
# 3. scholarship() тест
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.39, 15, False, 50),
        (3.0, 10, False, 50),
        (2.99, 20, False, 0),
        (3.8, 14, False, 70),
        (3.4, 11, False, 50),
        (4.0, 20, True, 0),
        (3.0, 15, True, 0),
    ],
)
def test_scholarship_rules(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits, violation",
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (5, -1, True),
    ],
)
def test_scholarship_invalid_inputs(
    gpa_val, credits, violation
):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, violation)


# ==========================================
# 4. total_score() тест
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_calculation(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=LAB_BUG),  # [Оюутны засвар]
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 5. Нэмэлт property тест
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (5, 10, 5, 5, 15),
        (10, 20, 10, 10, 30),
    ],
)
def test_total_score_always_between_0_and_100(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )
    assert 0 <= result <= 100


# ==========================================
# Давталт 1 (prompts/ai2.md, Prompt 2) — ChatGPT-ийн нэмэлт тестүүд
# ==========================================

# ==========================================
# 1. letter_grade() - мужийн доторх заагууд
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0.01, "F"),
        (59.98, "F"),
        (60.01, "D"),
        (69.98, "D"),
        (70.01, "C"),
        (79.98, "C"),
        (80.01, "B"),
        (89.98, "B"),
        (90.01, "A"),
        (99.99, "A"),
    ],
)
def test_letter_grade_fractional_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-0.001, 100.001],
)
def test_letter_grade_fractional_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. gpa() - хүчингүй онооны нэмэлт шалгалт
# ==========================================

@pytest.mark.parametrize(
    "scores",
    [
        [0, 101],
        [59, -0.01],
        [60, 100.01],
        [90, -0.001, 80],
        [100, 100.001],
    ],
)
def test_gpa_invalid_fractional_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([0.01], 0.0),
        ([59.98], 0.0),
        ([60.01], 1.0),
        ([69.98], 1.0),
        ([70.01], 2.0),
        ([79.98], 2.0),
        ([80.01], 3.0),
        ([89.98], 3.0),
        ([90.01], 4.0),
        ([99.99], 4.0),
    ],
)
def test_gpa_grade_boundaries(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


# ==========================================
# 3. scholarship() - оролтын заагууд
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (0, 0, 0),
        (4, 0, 50),
        (0, 15, 0),
        (3.8, 14.99, 70),
        (3.8, 15, 100),
        (3.4, 11.99, 50),
        (3.4, 12, 70),
        (3.0, 0, 50),
        (2.999, 15, 0),
        (3.799, 15, 70),
        (3.399, 12, 50),
    ],
)
def test_scholarship_boundary_values(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.001, 0),
        (4.001, 0),
        (0, -0.001),
        (4.001, -0.001),
    ],
)
def test_scholarship_fractional_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (0, 0),
        (3.0, 15),
        (3.4, 12),
        (3.8, 15),
        (4, 20),
    ],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


# ==========================================
# 4. total_score() - бутархай заагууд
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-0.001, 20, 5, 5, 15),
        (10.001, 20, 5, 5, 15),
        (5, -0.001, 5, 5, 15),
        pytest.param(5, 40.001, 5, 5, 15, marks=LAB_BUG),  # [Оюутны засвар]
        (5, 20, -0.001, 5, 15),
        (5, 20, 10.001, 5, 15),
        (5, 20, 5, -0.001, 15),
        (5, 20, 5, 10.001, 15),
        (5, 20, 5, 5, -0.001),
        (5, 20, 5, 5, 30.001),
    ],
)
def test_total_score_fractional_out_of_range(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0.001, 20, 5, 5, 15),
        (9.999, 20, 5, 5, 15),
        (5, 0.001, 5, 5, 15),
        (5, 39.999, 5, 5, 15),
        (5, 20, 0.001, 5, 15),
        (5, 20, 9.999, 5, 15),
        (5, 20, 5, 0.001, 15),
        (5, 20, 5, 9.999, 15),
        (5, 20, 5, 5, 0.001),
        (5, 20, 5, 5, 29.999),
    ],
)
def test_total_score_fractional_valid_values(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100
