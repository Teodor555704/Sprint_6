# Sprint_6: UI-автотесты для учебного сервиса «Яндекс.Самокат»

Автотесты покрывают сценарии учебного сервиса https://qa-scooter.praktikum-services.ru/

## Что проверяют тесты

Раздел «Вопросы о важном» (tests/test_faq.py) — клик по каждому из 8 вопросов
открывает соответствующий текст ответа. Отдельный тест на каждый вопрос,
данные передаются через параметризацию.

Заказ самоката (tests/test_order.py) — позитивный сценарий полного флоу заказа:
заполнение двух форм, подтверждение, всплывающее окно «Заказ оформлен»,
переход на главную по логотипу «Самоката» и на Дзен по логотипу Яндекса.
Точки входа: кнопка «Заказать» вверху и внизу страницы, два набора данных —
передаются через параметризацию.

## Структура проекта

- locators/ — локаторы элементов страниц (base_page_locators.py, main_page_locators.py, order_page_locators.py)
- pages/ — Page Object классы (base_page.py, main_page.py, order_page.py)
- tests/ — тесты (test_faq.py, test_order.py)
- conftest.py — фикстура с драйвером Mozilla Firefox
- data.py — URL, тестовые данные и тексты вопросов
- allure_results/ — результаты прогона для Allure
- allure_report/ — сгенерированный Allure-отчёт
- requirements.txt — зависимости проекта

## Как запустить

1. Установи Mozilla Firefox.
2. Установи зависимости: `pip install -r requirements.txt`
3. Запусти тесты: `pytest tests --alluredir=allure_results`
4. Посмотри отчёт: `allure serve allure_results`

## Технологии

Python 3, Pytest, Selenium WebDriver (Firefox), Allure, Page Object Model
## Как запустить

1. Установить зависимости: pip install -r requirements.txt
2. Запустить тесты: pytest tests --alluredir=allure-results
3. Открыть отчёт: allure serve allure-results
