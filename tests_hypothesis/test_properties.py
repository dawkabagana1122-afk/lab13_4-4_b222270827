"""Лаб 13, Хэсэг B — calc.py-ийн шинж чанарт суурилсан тестүүд (Hypothesis).

Oracle нь calc.py-ийн толгойн спецификаци. Ашигласан шинж чанарын төрлүүд:
  [ГАРАЛТ]   гаралтын олонлог
  [МУЖ]      муж / инвариант
  [АЛДАА]    алдааны гэрээ (хүчингүй оролт → ValueError)
  [МЕТАМОРФ] метаморф харьцаа
  [МОНОТОН]  монотон чанар
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

# --- Туслах стратегиуд ------------------------------------------------------

def nums(lo, hi, **kw):
    return st.floats(min_value=lo, max_value=hi, allow_nan=False, allow_infinity=False, **kw)


valid_score = nums(0, 100)
score_lists = st.lists(valid_score, min_size=1, max_size=20)
valid_gpa = nums(0, 4)
valid_credits = nums(0, 40)

# total_score-ийн талбар бүрийн СПЕЦИФИКАЦИЙН муж (код биш!)
SPEC = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}
FIELDS = list(SPEC)
valid_total_args = st.fixed_dictionaries({f: nums(lo, hi) for f, (lo, hi) in SPEC.items()})

GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}


# --- letter_grade -----------------------------------------------------------

# [ГАРАЛТ] хүчинтэй оноо бүр A–F-ийн аль нэгийг өгнө
@given(score=valid_score)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# [МОНОТОН] оноо өсөхөд үсгэн дүн буурахгүй
@given(a=valid_score, b=valid_score)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


# [АЛДАА] 0–100-аас гадуур оноо → ValueError (доод ба дээд тал)
@given(score=st.one_of(nums(-1000, 0, exclude_max=True), nums(100, 1000, exclude_min=True)))
def test_letter_grade_rejects_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# --- gpa --------------------------------------------------------------------

# [МУЖ] голч үргэлж 0–4 хооронд
@given(scores=score_lists)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# [МЕТАМОРФ] дарааллыг солих, жагсаалтыг давхардуулах нь голчийг өөрчлөхгүй
@given(scores=score_lists)
def test_gpa_permutation_and_duplication_invariant(scores):
    g = calc.gpa(scores)
    assert calc.gpa(list(reversed(scores))) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# [АЛДАА] хоосон жагсаалт → ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# --- scholarship ------------------------------------------------------------

# [ГАРАЛТ] зөвхөн 0, 50, 70, 100; зөрчилтэй бол үргэлж 0
@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_output_set(g, c, v):
    s = calc.scholarship(g, c, v)
    assert s in {0, 50, 70, 100}
    if v:
        assert s == 0


# [МОНОТОН] бусад нь ижил үед gpa өсөхөд тэтгэлэг буурахгүй
@given(a=valid_gpa, b=valid_gpa, c=valid_credits)
def test_scholarship_monotonic_in_gpa(a, b, c):
    lo, hi = sorted((a, b))
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# [АЛДАА] gpa 0–4-өөс гадуур эсвэл credits < 0 → ValueError
@given(
    g=st.one_of(nums(-100, 0, exclude_max=True), nums(4, 100, exclude_min=True)),
    c=valid_credits,
)
def test_scholarship_rejects_bad_gpa(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# --- total_score ------------------------------------------------------------

# [МУЖ] хүчинтэй оролтод нийт оноо 0–100 хооронд
@given(args=valid_total_args)
def test_total_score_in_range(args):
    assert 0 <= calc.total_score(**args) <= 100


# [МЕТАМОРФ] хоёр сорилын байрыг солиход нийт оноо өөрчлөгдөхгүй
@given(args=valid_total_args)
def test_total_score_quiz_swap_invariant(args):
    swapped = dict(args, quiz1=args["quiz2"], quiz2=args["quiz1"])
    assert calc.total_score(**swapped) == pytest.approx(calc.total_score(**args))


# [АЛДАА] ТАЛБАР БҮРД: тэр талбарыг спекийн мужаас гадуур (доод ЭСВЭЛ дээд),
# бусдыг нь хүчинтэй мужид үүсгэнэ → ValueError байх ёстой.
# B2: Hypothesis-ийн олсон сөрөг жишээг (lab = 40 + 1.0 = 41) @example-ээр тогтоосон —
# .hypothesis/ нь gitignore-д тул clone дээр санамсаргүй хайлт түүнийг дахин олохгүй байж болно.
# Нуугдсан алдаа: calc.py нь lab > 50 гэж шалгадаг (спек: 0-40). calc.py-г засахгүй тул
# зөвхөн "lab" параметрт xfail(strict=True): алдаа засагдвал XPASS → улаан болно.
LAB_BUG = pytest.mark.xfail(
    strict=True,
    reason="НУУГДСАН АЛДАА: total_score lab > 50 шалгадаг, спек 0-40 — lab=41 ValueError өгөхгүй",
)


@pytest.mark.parametrize(
    "field", [pytest.param(f, marks=LAB_BUG) if f == "lab" else f for f in FIELDS]
)
@given(args=valid_total_args, below=st.booleans(), delta=nums(0.01, 20))
@example(
    args={"att": 0.0, "lab": 0.0, "quiz1": 0.0, "quiz2": 0.0, "exam": 0.0},
    below=False,
    delta=1.0,
)
def test_total_score_rejects_each_field_out_of_spec(field, args, below, delta):
    lo, hi = SPEC[field]
    bad = dict(args, **{field: lo - delta if below else hi + delta})
    with pytest.raises(ValueError):
        calc.total_score(**bad)
