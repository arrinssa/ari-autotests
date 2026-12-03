# Автотесты API в пайплайне

На каждый коммит GitHub Actions запускает pytest-тесты API и публикует отчёт в CI.

## Локальный запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest --html=reports/report.html --self-contained-html --junitxml=reports/junit.xml
```

HTML-отчёт: `reports/report.html`.

## Что делает CI

1. Ставит Python 3.12 и зависимости.
2. Запускает `pytest` на каждом `push` и `pull_request`.
3. Сохраняет артефакт `api-test-report` (`report.html` + `junit.xml`).
4. Показывает результаты тестов во вкладке Checks / Summary.
