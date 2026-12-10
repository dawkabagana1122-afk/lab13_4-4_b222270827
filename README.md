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
