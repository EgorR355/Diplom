# Chitai-Gorod Autotests

Автотесты для веб-приложения «Читай-город» (UI + API).

## Стек
- Python 3.15
- pytest
- Selenium (UI)
- Requests (API)
- Allure

## Установка
```bash
python -m venv venv
venv\Scripts\activate 
pip install -r requirements.txt

## Структура проекта
chitai-gorod-autotests/
├── api_client/ # обёртка Requests
├── pages/ # Page Object (Selenium)
├── tests/ # тесты
│ ├── test_api.py # API-тесты (6)
│ └── test_ui.py # UI-тесты (5)
├── config.py # настройки
├── conftest.py # фикстуры
├── requirements.txt
└── README.md

## Настройка
Копировать .env.example в папку .env, заполнить API_TOKEN взяв его из DevTools приложения в разделе Application. В колонке Cookies выбрать адрес сайта. Найти access-token, это то, что нужно.
Важно отметить, вставлять не весь токен. У вас будет Bearer%20eyJ0e.... Нужно, что было Bearer eyJ0e, без %20, иначе всё сломается.

## Запуск тестов
pytest -v # Все тесты
pytest tests/test_api.py # API тесты
pytest tests/test_ui.py # UI тесты

## Примечание о skipped
Из-за Cloudflare 403 некоторые API тесты проваливаются, так как срабатывает защита сайта. Было принято решение, что такие тесты будут помечены как skipped.

## Результат
- API: 2 passed, 4 skipped
- UI: 5 passed