# AI 2 — ChatGPT

- **AI:** ChatGPT (OpenAI), загвар **GPT-6** (ChatGPT апп-ын дээд талд харагдсан нэр)
- **Огноо:** 2026-12-10
- **Орчин:** ChatGPT iPhone апп, **шинэ чат** (өмнөх контекстгүй, нуугдсан алдааны талаар сануулаагүй)
- **Өгсөн оролт:** доорх prompt + `calc.py`-ийн бүтэн текст (толгойн docstring-той)

Prompt 1 нь AI 1-ийнхтэй ижил тул хоёр AI ижил нөхцөлд харьцуулагдсан.

## Prompt 1 (эхний багц)

````
Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд,
parametrize ашигла. Спецификаци нь docstring-д бий.
Тестийн хүлээгдэж буй утгыг КОДООС биш, зөвхөн docstring-ийн спецификациас гарга.
Нэг файл: tests_ai2/test_calc.py (модулийг `import calc` гэж импортло).

```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```
````

ChatGPT кодын хамт «Илрүүлэхээр төлөвлөсөн зориудын алдаа» гэсэн тайлбар бичсэн: «`total_score()` функцэд лабораторийн дээд хязгаарыг 50 гэж бичсэн нь docstring-ийн 40 гэсэн спецификацитай зөрчилдөж байна. Тест `lab=41` үед алдааг илрүүлнэ.»

## Prompt 2 (хэмжүүрээр давталт, мөн чатад)

```
Таны тестүүдийн хамралт:
results/cov-ai2-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
pytest-cov --cov-branch --cov-report=term-missing-ийн Missing багана ХООСОН.
Таны 62 тестээс 1 нь унасан: test_total_score_invalid_inputs[5-41-5-5-15] — DID NOT RAISE ValueError.

Хамралт 100 % ч тестийн багц бүрэн гэсэн үг биш. Спецификацийн дагуу дутуу
үлдсэн зааг утгуудыг (мужийн дотор талын яг зааг, бутархай оноогоор заагаас
давсан утга, gpa-д хүчингүй оноо, scholarship-ийн оролтын зааг) нөхсөн нэмэлт
тест бич. Хүлээгдэж буй утгыг спецификациас гарга.
Зөвхөн НЭМЭЛТ тестүүдийг нэг кодын блокт өг (өмнөх тестүүдийг давтах хэрэггүй).
```

Хариуд нь ирсэн нэмэлт тестүүдийг `tests_ai2/test_calc.py`-ийн төгсгөлд «Давталт 1» гарчгийн доор өөрчлөлтгүйгээр нэмсэн.
