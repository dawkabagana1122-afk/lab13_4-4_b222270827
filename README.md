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
