# Лаборатори 13 — Автомат тест үүсгэлт

Оюутан С. Энхбаяр /B232270153/

Энэ лабораторид Pynguin, Hypothesis, Codex болон Claude Sonnet 5.5-аар үүсгэсэн тестүүдийг ижил `calc.py` модуль дээр харьцуулна. Хүлээгдэж буй зан төлөвийг `calc.py`-ийн толгойн docstring-д тодорхойлсон.

## WSL дээр орчин бэлдэх

Репогийн үндсэн хавтсаас дараах командыг ажиллуулна.

```bash
python3 -m venv ~/.venvs/fcsa313-lab13
source ~/.venvs/fcsa313-lab13/bin/activate
python -m pip install -r requirements.txt
python -c "import calc; print(calc.letter_grade(95))"
```

Сүүлийн команд `A` хэвлэнэ.

Ашигласан орчин нь WSL2, Ubuntu 24.04.3 LTS, Python 3.12.3.

### Багцын хувилбарууд


- pytest 8.4.2
- pytest-cov 7.1.0
- Hypothesis 6.170.35
- Pynguin 0.48.0
- mutmut 3.10.0
