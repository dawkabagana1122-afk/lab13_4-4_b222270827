# Лаб 13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)

**Овог нэр:** Д.Алтанбагана
**Оюутны код:** B222270827

```
$ python3 --version
Python 3.13.18
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Бай модуль: `calc.py` (`letter_grade`, `gpa`, `scholarship`, `total_score`). Толгойн docstring нь спецификаци (oracle) болно. `calc.py`-г лабын турш **өөрчлөөгүй**.

## Орчин

```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
python3 -c "import calc; print(calc.letter_grade(95))"   # → A
mkdir -p results
```

`pyproject.toml` нь `pythonpath = ["."]` ба `--import-mode=importlib`-ийг тохируулдаг. Түүнгүйгээр `tests_*/`-аас `import calc` ажиллахгүй, мөн ижил нэртэй `test_calc.py` файлууд мөргөлддөг. `covpct.py` нь хамралтын JSON-оос Line % ба Branch %-ийг тусад нь гаргана.

> **Түүхийн тайлбар:** Эхний хоёр commit (2026-12-09) багшийн анхны starter дээр хийгдсэн (Pynguin 120 с). 2026-12-10-нд багш шинэчилсэн starter.zip ба заавар илгээсэн. Тиймээс «Starter» commit-оор шинэ файлуудыг нэмж, Хэсэг A-г шинэ журмаар (60 с, `results/`-д tee, JSON хамралт) дахин хийсэн. Доорх бүх тоо шинэ ажиллуулалтынх.

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
        --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

Pynguin 60 секундэд 24 тест үүсгэсэн (`tests_pynguin/test_calc.py`). Үр дүн: **23 passed, 1 xfailed** (`results/pytest-pynguin.txt`).

```
results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

| Хэмжүүр | Утга |
|---|---|
| Тест | 24 (23 passed, 1 xfailed) |
| Line coverage | **97.4 %** (38/39) |
| Branch coverage | **96.7 %** (29/30) |
| Хамраагүй | `calc.py:51` — `scholarship`-ийн `return 100` (gpa ≥ 3.8 ба credits ≥ 15) |

Pynguin санамсаргүй хайлт хийдэг тул ажиллуулалт бүрд тест ба хамралт өөр гарна. Анхны starter дээрх 120 секундын ажиллуулалт 28 тест, 100/100 % өгсөн бол энэ удаа 100 онооны тэтгэлгийн салбарт хүрээгүй.

### Үүссэн тестийн ажиглалт

```python
def test_7():
    var_38 = True
    var_47 = calc_.total_score(att=var_38, lab=var_38, quiz1=var_38, quiz2=var_38, exam=var_38)
    assert var_47 == 5
```
Type hint байхгүй тул Pynguin `True`-г тоо болгон өгсөн. Python-д `True == 1` учраас нийлбэр 5 болно. `assert var_47 == 5` гэсэн утгыг спецификациас биш, кодыг ажиллуулж гарсан утгаас хуулсан. Энэ бол **regression маягийн** oracle юм. Хүн `total_score(True, True, ...)` гэж хэзээ ч бичихгүй.

```python
def test_23():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=539.6, has_violation=set())
    assert var_0 == 70
```
70-ын салбарыг шалгасан ч `credits=539.6` нь заагийн утга биш. Хүн 3.4/12 гэх мэт заагийг сонгох байсан. `has_violation=set()` нь «худал» гэж тооцогддог хоосон олонлог юм.

```python
def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-2314, quiz1=367.43,
                          quiz2="ynNBon.[*uyrZ8*n", exam=lambda *args, **kwargs: -2296)
```
`ValueError` эхний буруу талбар (`lab=-2314`) дээр шидэгддэг тул мөр, lambda зэрэг бусад аргумент огт хамаагүй. Энэ нь алдааны замыг хамарч байгаа ч ямар заагийг шалгаж буйг харуулдаггүй. Мөн `test_3`, `test_18` нь бусад тестийн эхний хэсгийг давтсан илүүдэл тестүүд.

**Хүний бичсэн тестээс ялгаа:** хүн спецификацийн заагийг (89.99/90, 3.8/15, 0/10/40/30) зориуд сонгож, хүлээгдэж буй утгыг спецификациас гаргадаг. Тестийн нэр нь шалгаж буй зүйлээ хэлдэг. Pynguin салбар нээх утгыг хайлтаар олдог тул утгууд нь санамсаргүй, нэрс нь утгагүй (`test_7`, `var_38`) байдаг.

### Pynguin-ий `xfail(strict=True)`

```python
@pytest.mark.xfail(strict=True)
def test_6():
    var_1 = calc_.gpa(scores=[3.8, 1])
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    calc_.letter_grade(score=True)
    calc_.letter_grade(score={-1516.81, True, 182})
```
Сүүлийн мөрөнд `letter_grade`-д **олонлог** өгсөн. `score < 0` харьцуулалт `set` ба `int`-ийн хооронд `TypeError` шиддэг. Энэ нь `calc.py`-ийн шалгадаг `ValueError` биш. Pynguin хүлээгээгүй exception-ийг `pytest.raises`-аар бус `xfail(strict=True)`-ээр «энэ тест унах ёстой» гэж тэмдэглэдэг. Энэ нь **алдаа олсон гэсэн үг биш**: спецификаци нь `score`-ийг тоо гэж үздэг тул тоо биш оролтод `TypeError` гарах нь хэвийн. Pynguin спецификацийг мэдэхгүй тул зүгээр л «ийм exception гарсан» гэдгийг тэмдэглэсэн.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 24 тестийн аль нь ч `total_score`-ийг хүчинтэй мужийн дээд заагаас бага зэрэг давсан утгаар дуудаагүй. `test_8`, `test_16`, `test_20` гэх мэт алдааны замын тестүүд бүгд эхний талбар эсвэл маш том утга (`lab=3222`, `exam=6333`) дээр `ValueError` авсан. Тиймээс алдаатай зан төлөвийг «зөв» гэж assert хийж хадгалсан тест ч байхгүй. Хэрэв ийм оролт олдсон бол Pynguin кодын буцаасан буруу утгыг хүлээгдэж буй утга болгон тэмдэглэх байсан. Учир нь түүний assertion бүр «код одоо юу хийж байна» гэдгийг л бичдэг, спецификацийн docstring-ийг уншдаггүй. 97 %-ийн хамралт нь бараг бүх мөр, салбар ажилласныг харуулна, гэхдээ гаралт **зөв** эсэхийг огт хэлэхгүй. Энэ нь «өндөр хамралт ≠ алдаагүй» гэдгийн жишээ юм.

## Хэсэг B: Hypothesis — шинж чанарт суурилсан тест

`tests_hypothesis/test_properties.py` дотор **12 шинж чанар** бичсэн. Тэдгээр нь **5 өөр төрөлд** хуваагдана. Сүүлийн шинж чанар 5 талбар тус бүрээр parametrize хийгдсэн тул нийт 16 тест болно.

| # | Шинж чанар | Төрөл | Функц |
|---|---|---|---|
| 1 | `test_letter_grade_in_valid_set` — 0–100 → {A,B,C,D,F} | Гаралтын олонлог | letter_grade |
| 2 | `test_letter_grade_monotonic` — оноо өсөхөд дүн буурахгүй | Монотон | letter_grade |
| 3 | `test_letter_grade_rejects_out_of_range` — <0 эсвэл >100 → ValueError | Алдааны гэрээ | letter_grade |
| 4 | `test_gpa_in_range` — голч 0–4 | Муж/инвариант | gpa |
| 5 | `test_gpa_permutation_and_duplication_invariant` — эргүүлэх, давхардуулахад голч өөрчлөгдөхгүй | Метаморф | gpa |
| 6 | `test_gpa_empty_raises` — `[]` → ValueError | Алдааны гэрээ | gpa |
| 7 | `test_scholarship_output_set` — зөвхөн {0,50,70,100}, зөрчилтэй бол 0 | Гаралтын олонлог | scholarship |
| 8 | `test_scholarship_monotonic_in_gpa` — gpa өсөхөд тэтгэлэг буурахгүй | Монотон | scholarship |
| 9 | `test_scholarship_rejects_bad_gpa` — gpa <0 эсвэл >4 → ValueError | Алдааны гэрээ | scholarship |
| 10 | `test_total_score_in_range` — хүчинтэй оролтод 0–100 | Муж/инвариант | total_score |
| 11 | `test_total_score_quiz_swap_invariant` — quiz1↔quiz2 солиход нийлбэр ижил | Метаморф | total_score |
| 12 | `test_total_score_rejects_each_field_out_of_spec[att/lab/quiz1/quiz2/exam]` | Алдааны гэрээ | total_score |

**Өргөн мужтай үүсгэлт (#12):** талбар бүрийн мужийг **спецификациас** (`SPEC = {"att": (0,10), "lab": (0,40), ...}`) авсан, кодоос биш. Тухайн талбарыг мужаас `delta ∈ [0.01, 20]`-ийн зайд **доод ЭСВЭЛ дээд** талд гаргаж, бусад 4 талбарыг хүчинтэй мужид нь үүсгэнэ. Ингэснээр «нэг талбар буруу, бусад нь зөв» гэсэн тохиолдол тогтмол үүснэ. Багшийн хэмжилтээр бүх талбарыг нэг дор өргөн мужаас санамсаргүй үүсгэхэд ийм тохиолдол ховор байдаг.

### Нуугдсан алдаа олдсон — сөрөг жишээ

```bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt   # 1 failed, 15 passed
```

Hypothesis-ийн хумисан (shrink хийсэн) хамгийн жижиг сөрөг жишээ (`results/hypothesis-bug.txt`):

```
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_rejects_each_field_out_of_spec(
E           field='lab',
E           args={'att': 0.0,
E               'lab': 0.0,
E               'quiz1': 0.0,
E               'quiz2': 0.0,
E               'exam': 0.0},  # or any other generated value
E           below=False,
E           delta=1.0,
E       )
========================= 1 failed, 15 passed in 0.83s =========================
```

Энэ нь `total_score(att=0, lab=41, quiz1=0, quiz2=0, exam=0)` дуудалт юм. Спецификацид **«лаб 0-40 … гадуур бол ValueError»** гэсэн боловч код 41-ийг хүлээж аваад `41` буцаасан. Кодыг харахад шалгалт нь `if lab < 0 or lab > 50:` гэж бичигдсэн байна. Алдааны мессеж нь «Лаб 0-40 хооронд» гэсэн атлаа дээд хязгаарыг **50** гэж шалгаж байна. Тиймээс `40 < lab ≤ 50` мужийн утгууд хүлээн авагдана. Үр дагавар нь `total_score(10, 50, 10, 10, 30) = 110` болж, спецификацийн «буцаах утга **ҮРГЭЛЖ 0-100**» гэсэн баталгаа зөрчигдөнө.

#10 (`0 ≤ total ≤ 100`) шинж чанар энэ алдааг барьж чадаагүй. Учир нь тэр зөвхөн спецификацийн хүчинтэй мужид (lab ≤ 40) оролт үүсгэдэг тул алдаатай мужид хэзээ ч ордоггүй. Алдааг зөвхөн **заагийн гадна** туршсан алдааны гэрээ (#12) олсон.

**Миний property-ийн алдаа (hallucination биш, өөрийн алдаа):** эхний хувилбарт `delta = floats(0, 20, exclude_min=True)` гэж бичсэн байсан. Тэгэхэд Hypothesis `field='att', delta=5e-324` гэсэн «сөрөг жишээ» гаргасан. `10 + 5e-324` нь float-оор дугуйрахдаа яг `10.0` болдог тул утга мужаас огт гараагүй. Энэ нь код биш, **тестийн** алдаа байсан. `delta`-ийн доод хязгаарыг 0.01 болгож зассаны дараа зөвхөн `lab` унасан. Hypothesis тестийн өөрийнх нь буруу таамаглалыг ч ингэж ил гаргадаг.

### B2: Сөрөг жишээг `@example` + `xfail(strict=True)`-ээр тогтоосон

Hypothesis-ийн олсон жишээ зөвхөн `.hypothesis/` санд хадгалагддаг. Энэ сан `.gitignore`-д байгаа тул багшийн clone дээр санамсаргүй хайлт тэр жишээг дахин олохгүй байж болно. Тиймээс сөрөг жишээг тестэд шууд бичиж тогтоосон. `calc.py`-г **засаагүй**.

```python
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
def test_total_score_rejects_each_field_out_of_spec(field, args, below, delta): ...
```

- `xfail` нь зөвхөн `lab` параметрт тавигдсан. Бусад 4 талбарын алдааны гэрээ ердийнхөөрөө шалгагдсаар байна. Тэдгээрт `@example` (жишээ нь att = 11) зөв `ValueError` өгдөг тул ногоон гарна.
- `strict=True`-ийг шалгасан: репоны гадна хуулбар дээр `lab > 50`-г `lab > 40` болгож засаад ажиллуулахад `[lab]` тест XPASS болж **FAILED** гарсан (1 failed, 15 passed). Тэгэхээр алдаа засагдвал тэмдэглэгээг авах хэрэгтэйг тест өөрөө сануулна.

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
       --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

```
======================== 15 passed, 1 xfailed in 0.73s =========================
results/cov-hypothesis.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

| Хэмжүүр | Утга |
|---|---|
| Тест | 16 (15 passed, 1 xfailed) |
| Line coverage | **97.4 %** (38/39) |
| Branch coverage | **96.7 %** (29/30) |
| Хамраагүй | `calc.py:63` — `raise ValueError("Лаб 0-40 хооронд")` |

**Хамраагүй мөрийн учир:** `[lab]` тестийн `@example` эхэнд ажиллаж унадаг. Тэгмэгц Hypothesis санамсаргүй үүсгэлтээ зогсоодог тул `lab < 0` (доод тал) тохиолдол хэзээ ч ажиллахгүй, 63-р мөр хамрагдахгүй үлддэг. Өөрөөр хэлбэл яг алдаатай талбарын шалгалтын мөр л хамрагдаагүй. Гэвч энэ багц нуугдсан алдааг олсон цорын ганц арга бол Hypothesis. Харин Pynguin ижил 97.4 / 96.7 %-тай байж алдааг олоогүй. Хамралтын тоо ижил байхад алдаа олох чадвар огт өөр байна.

## Хэсэг C: LLM — хоёр AI-гийн уралдаан

### AI 1 — Claude (Claude Opus 5.5, Claude Code), 2026-12-10

Prompt-ууд: `prompts/ai1.md`. Багц: `tests_ai1/test_calc.py`.

> **Хараат бус байдал:** AI 1 нь Хэсэг A, B-г хийсэн Claude Code session юм. Тиймээс нуугдсан алдааг өмнө нь мэдэж байсан. AI 1-ийн «алдааг олсон» гэсэн үр дүнг бие даасан нотолгоо гэж үзэхгүй. Бие даасан харьцуулалт нь AI 2 (өмнөх контекстгүй шинэ чат).

**Эхний ажиллуулалт** (`results/ai1-first-run.txt`): **2 failed, 48 passed**.

| Тест | Алдааны мөр | Аль нь буруу (AI / код) | Юу хийсэн |
|---|---|---|---|
| `test_total_score_out_of_range_raises[lab-high]` — `total_score(0, 41, 0, 0, 0)` | `Failed: DID NOT RAISE <class 'ValueError'>` | **Код.** Спек «лаб 0-40, гадуур бол ValueError», код `lab > 50` шалгадаг | Устгаагүй. `xfail(strict=True)` |
| `test_total_score_never_exceeds_100` — `total_score(10, 50, 10, 10, 30)` | `Failed: DID NOT RAISE <class 'ValueError'>` (код 110 буцаана) | **Код.** Спек «буцаах утга ҮРГЭЛЖ 0-100» | Устгаагүй. `xfail(strict=True)` |

AI 1-ийн багцад **hallucination олдоогүй**. Улаан болсон 2 тест хоёулаа кодын буруу байсан. Тиймээс засах, хасах тест гараагүй.

**Хэмжүүрээр давталт (Prompt 2):**

| | Тест | Line | Branch |
|---|---|---|---|
| Өмнө (`results/cov-ai1-before.json`) | 50 (48 passed, 2 xfailed) | 39/39 = **100.0 %** | 30/30 = **100.0 %** |
| Дараа (`results/cov-ai1-after.json`) | 65 (62 passed, 3 xfailed) | 39/39 = **100.0 %** | 30/30 = **100.0 %** |

Эхний багц аль хэдийн бүх мөр, салааг хамарсан тул Missing багана хоосон байсан. Давталтаар хамралт өөрчлөгдөөгүй. Харин 15 тест нэмэгдсэн нь мужийн дотор талын зааг (`lab=40` хүлээн авагдана), бутархай оноогоор заагаас давах тохиолдол (`lab=40.01` → `xfail`-тай 3 дахь алдааны тест) зэрэг юм. Эдгээр тест `<`-ийг `<=` болгох төрлийн алдааг барина, гэхдээ хамралтын тоонд огт харагдахгүй. Хамралт 100 % болсны дараа хамралтын «дутуу мөр» гэсэн хэмжүүр цааш юу нэмэхийг чиглүүлж чадахгүй. Тэр үед спецификацийн зааг л цорын ганц чиглүүлэгч болно.

### AI 2 — ChatGPT (GPT-6), 2026-12-10

Prompt-ууд: `prompts/ai2.md`. Багц: `tests_ai2/test_calc.py`. ChatGPT-ийн кодыг **өөрчлөлтгүй** хуулсан. Миний хийсэн засварууд нь `# [Оюутны засвар]` тэмдэгтэй хоёр мөр болон `LAB_BUG` тодорхойлолт юм.

Шинэ чатад (өмнөх контекстгүй) AI 1-тэй **ижил** prompt өгсөн. ChatGPT тестийн хамт «`total_score()` функцэд лабораторийн дээд хязгаарыг 50 гэж бичсэн нь docstring-ийн 40 гэсэн спецификацитай зөрчилдөж байна» гэж нуугдсан алдааг **тайлбартаа шууд нэрлэсэн**.

**Эхний ажиллуулалт** (`results/ai2-first-run.txt`): **1 failed, 61 passed**.
**Давталтын тестийн эхний ажиллуулалт** (`results/ai2-iter-first-run.txt`): **1 failed, 127 passed, 1 xfailed**.

### Засварын бүртгэл (AI 1 ба AI 2)

| AI | Тест | Алдааны мөр | Аль нь буруу (AI / код) | Юу хийсэн |
|---|---|---|---|---|
| AI 1 | `test_total_score_out_of_range_raises[lab-high]` — `(0, 41, 0, 0, 0)` | `DID NOT RAISE <class 'ValueError'>` | **Код** (спек: лаб 0-40) | `xfail(strict=True)`, устгаагүй |
| AI 1 | `test_total_score_never_exceeds_100` — `(10, 50, 10, 10, 30)` | `DID NOT RAISE <class 'ValueError'>` | **Код** (спек: үргэлж 0-100, код 110 буцаана) | `xfail(strict=True)`, устгаагүй |
| AI 1 | `test_total_score_fractional_out_of_range_raises[lab=40.01]` (давталт) | ногоон болгохоос өмнө xfail тавьсан | **Код** | `xfail(strict=True)`, устгаагүй |
| AI 2 | `test_total_score_invalid_inputs[5-41-5-5-15]` | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)`, устгаагүй |
| AI 2 | `test_total_score_fractional_out_of_range[5-40.001-5-5-15]` (давталт) | `DID NOT RAISE <class 'ValueError'>` | **Код** | `xfail(strict=True)`, устгаагүй |

**Hallucination:** энэ туршилтад **0**. Хоёр AI-ийн нийт 194 тестээс спецификацийг буруу ойлгосон хүлээлттэй тест гараагүй. Улаан болсон 5 тест бүгд кодын буруу байсан тул засах, хасах тест гараагүй. Hallucination-ий жишээг зориуд зохиохгүйн тулд бодит үр дүнг тэр чигээр нь бичсэн. Хоёр AI-ийг hallucination-аас хамгаалсан хүчин зүйлс:
1. Спецификаци нь богино, тоон хязгаартай байсан.
2. Prompt-д «хүлээгдэж буй утгыг кодоос биш, спецификациас гарга» гэж тодорхой хэлсэн.
3. Ихэнх тест нь зааг утга байсан тул тооцоолол шаардсан хүлээлт цөөн (жишээ нь `gpa([95, 85, 75, 65, 50]) == 2.0`).

Ажиглалт: AI 2-ын `test_total_score_always_between_0_and_100` («Нэмэлт property тест») нь зөвхөн хүчинтэй оролт ашигладаг. Тиймээс Hypothesis-ийн #10 шинж чанартай адил алдааг барьж чадахгүй. Алдааг зөвхөн заагийн **гадна** талын `lab=41` ба `lab=40.001` тестүүд барьсан.

**Хэмжүүрээр давталт:**

| | Тест | Line | Branch |
|---|---|---|---|
| Өмнө (`results/cov-ai2-before.json`) | 62 (61 passed, 1 xfailed) | 39/39 = **100.0 %** | 30/30 = **100.0 %** |
| Дараа (`results/cov-ai2-after.json`) | 129 (127 passed, 2 xfailed) | 39/39 = **100.0 %** | 30/30 = **100.0 %** |

AI 1-тэй адил эхний багц аль хэдийн 100 % хамралттай байсан. Давталт хамралтын тоог өөрчлөөгүй. Гэхдээ 67 зааг тест нэмж, нуугдсан алдааг 2 дахь өөр оролтоор (`lab=40.001`) барьсан.

### Аль нэг AI нуугдсан алдааг олсон уу?

**Тийм, хоёулаа.** AI 2 бие даасан нөхцөлд (шинэ чат) алдааг олж, тайлбартаа нэрлэсэн. AI 1-ийн үр дүн бие даасан биш, учир нь энэ session алдааг өмнө нь мэдэж байсан. Энэ нь **спецификаци өгсөн** учраас л боломжтой болсон. Хоёр AI хоёулаа `lab` 0-40, «гадуур бол ValueError» гэсэн docstring-ийг уншиж, тест бүрийн хүлээгдэж буй утгыг тэндээс гаргасан. Тэгэхээр `lab=41` → `ValueError` гэж бичихэд код түүнийг хүлээж аваад тест унасан. Хэрэв зөвхөн кодыг (docstring-гүй) өгсөн бол AI хүлээлтээ `lab > 50` гэсэн кодоос гаргах байсан. Тэр үед Pynguin-тай адил алдааг «зөв» зан төлөв гэж тэмдэглэх байсан. Oracle нь спецификацийн текст бөгөөд түүнийг уншиж чаддаг нь LLM-ийн Pynguin-аас давуу тал юм.

## Харьцуулалт

Тоо бүр `results/`-ийн JSON-оос (`python covpct.py results/cov-*.json`) авсан. AI-уудын тоо нь давталтын дараах (`*-after.json`) утга.

| Арга | Line % | Branch % | Тест (passed / xfailed) | Нуугдсан алдааг олсон уу? |
|---|---|---|---|---|
| Pynguin (60 с) | 97.4 (38/39) | 96.7 (29/30) | 23 / 1 | **Үгүй.** Assertion нь одоогийн зан төлөвийг тэмдэглэдэг, `40 < lab ≤ 50` мужид ороогүй |
| Hypothesis | 97.4 (38/39) | 96.7 (29/30) | 15 / 1 | **Тийм.** Талбар бүрийн алдааны гэрээ: `lab=41` (хумисан жишээ) |
| AI 1 — Claude (Opus 5.5) | 100.0 (39/39) | 100.0 (30/30) | 62 / 3 | **Тийм.** `lab=41`, `lab=40.01`, `(10,50,10,10,30)`. Бие даасан биш, алдааг өмнө нь мэдэж байсан |
| AI 2 — ChatGPT (GPT-6) | 100.0 (39/39) | 100.0 (30/30) | 127 / 2 | **Тийм.** `lab=41`, `lab=40.001`. Тайлбартаа алдааг нэрлэсэн |
