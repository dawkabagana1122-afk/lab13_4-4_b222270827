# Лаб 13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
Оюутан: B222270827

Бай модуль: `calc.py` (`letter_grade`, `gpa`, `scholarship`, `total_score`). Толгойн docstring нь спецификаци (oracle) болно.

## Орчин

```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 -c "import calc; print(calc.letter_grade(95))"   # → A
```

| Хэрэгсэл | Хувилбар |
|---|---|
| Python | 3.13 (macOS) |
| pytest / pytest-cov | 8.4.2 / 7.1.0 |
| Pynguin | 0.48.0 |
| Hypothesis | 6.170.35 |
| mutmut | 3.10.0 |

`pytest.ini`-д `pythonpath = .` гэж тохируулсан. Ингэхгүй бол `tests_*/` доторх тестүүд `import calc`-ийг олохгүй (`ModuleNotFoundError`).

## Хэсэг A: Pynguin — хайлтад суурилсан үүсгэлт

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
        --output-path tests_pynguin --maximum-search-time 120
pytest tests_pynguin -q
pytest tests_pynguin --cov=calc --cov-report=term-missing --cov-branch
```

Pynguin 120 секундэд 28 тест (`tests_pynguin/test_calc.py`) үүсгэсэн. Бүгд ногоон: **28 passed**. Ажиллуулсан лог: `results/pynguin-run.txt`.

| Хэмжүүр | Утга |
|---|---|
| Line coverage | **100 %** (39/39 statement) |
| Branch coverage | **100 %** (30/30 branch) |
| Тестийн тоо | 28 (бүгд ногоон) |

Хамралтын бүтэн гаралт: `results/pynguin-coverage.txt`.

### Үүссэн тестийн ажиглалт

```python
def test_27():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=80, has_violation=[])
    assert var_0 == 70
```
Энэ тест `scholarship`-ийн 70-ын салбарыг шалгана. `has_violation`-д `False`-ийн оронд хоосон жагсаалт `[]` өгсөн. Python-д энэ нь «худал» гэж тооцогдох тул ажилласан. Хүн ингэж бичихгүй. Pynguin төрлийн мэдээлэлгүй (type hint байхгүй) үед санамсаргүй төрлүүд (`set()`, `None`, `[]`, `bytes`) туршиж үздэг.

```python
def test_5():
    var_5 = calc_.gpa(scores=[64])
    assert var_5 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_52 = calc_.total_score(att=var_5, lab=var_5, quiz1=var_5, quiz2=var_5, exam=var_5)
    assert var_52 == pytest.approx(5.0, abs=0.01, rel=0.01)
```
Нэг функцийн гаралтыг (`gpa` → 1.0) дараагийн функцийн оролт болгон гинжилдэг. Хувьсагчдын нэр утгагүй (`var_5`, `var_52`). `assert`-ын утга (1.0, 5.0) нь спецификациас биш, **кодыг ажиллуулаад гарсан утгыг хуулж бичсэн** зүйл. Энэ бол regression маягийн oracle юм.

```python
def test_16():
    ...
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=-575,
                          quiz1=b"\x98\x94l\xeb...", quiz2=bytes, exam=bytes)
```
Алдааны замыг шалгахдаа `bytes`, `dict`, мөр гэх мэт хачин төрлүүдийг аргумент болгон өгдөг. Үнэндээ `ValueError` эхний буруу аргумент (`lab=-575`) дээр шидэгддэг тул бусад аргументын утга огт хамаагүй. Мөн `test_1`, `test_22`, `test_24` нь бусад тестийн эхний хэсгийг давтсан илүүдэл тестүүд.

**Хүний бичсэн тестээс ялгаа:** хүн спецификацийн заагийг (89.99/90, 3.8/15 кредит, 0/10/40/30 гэх мэт) зориуд сонгож, хүлээгдэж буй утгыг спецификациас гаргаж бичдэг. Тестийн нэр нь шалгаж буй зүйлээ илэрхийлдэг. Pynguin салбар бүрийг хамрах утгыг хайлтаар олдог. Түүний сонгосон утгууд (2085.81, 1333.19, -2776.17) салбарыг нээхэд хангалттай ч заагийн утга биш. Тест бүрийн зорилгыг уншиж ойлгоход хэцүү.

### Pynguin нуугдсан алдааг олсон уу?

**Үгүй.** 28 тест бүгд ногоон, хамралт 100/100 % байхад алдаа илрээгүй. Pynguin-ий assertion бүр нь «одоо код юу буцааж байна» гэдгийг тэмдэглэдэг бөгөөд спецификацийн docstring-ийг уншдаггүй. Тиймээс кодын буруу зан төлөвийг «буруу» гэж хэлж чадахгүй. Тест алдаатай мужид орсон ч алдаатай утгыг зөв хариу болгон бичих байсан. Мөн ямар нэг шалгалтын салбар нээгдэхэд тэр салбарын заагийн ойролцоох утгыг (жишээ нь хүчинтэй мужийн дээд хязгаараас бага зэрэг их утгыг) турших шаардлагагүй тул хайлт тийшээ чиглэдэггүй. Энэ нь **100 % хамралт ≠ алдаагүй** гэдгийг харуулна. Pynguin-ий тестүүд кодын ирээдүйн өөрчлөлтөөс хамгаалах regression хамгаалалт болдог ч алдаа илрүүлэгч биш.
