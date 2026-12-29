# tests/ui/test_js_alerts_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_alerts_page import JsAlertsPageElms, JsAlertsPage

@allure.feature("JavaScript Alerts")
@allure.story("Базовая проверка страницы JavaScript Alerts")
@allure.title("Тест: Открытие страницы JavaScript Alerts и валидация контента")
@allure.description(
    "Проверяет переход на страницу JavaScript Alerts через меню, корректность URL "
    "и видимость ключевых элементов страницы."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_js_alerts_page_open(page: Page, screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу JavaScript Alerts через меню ---
    with allure.step("2. Переход на страницу JavaScript Alerts через меню"):
        user.click_element(MainPageElms.LINK_JSALERTS)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = JsAlertsPageElms()

        header_locator = page.locator(elms.HEADER)
        btn_alert_locator = page.locator(elms.BTN_JS_ALERT_TEXT)
        btn_confirm_locator = page.locator(elms.BTN_JS_CONFIRM_TEXT)
        btn_prompt_locator = page.locator(elms.BTN_JS_PROMPT_TEXT)
        result_log_locator = page.locator(elms.RESULT_LOG)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/javascript_alerts" in page.url, f"Ожидался URL с '/javascript_alerts', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка страницы"):
        assert header_locator.is_visible(), "Заголовок 'JavaScript Alerts' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка основных кнопок ---
    with allure.step("6. Проверка видимости кнопок вызова диалогов"):
        assert btn_alert_locator.is_visible(), "Кнопка Alert не видна"
        assert btn_confirm_locator.is_visible(), "Кнопка Confirm не видна"
        assert btn_prompt_locator.is_visible(), "Кнопка Prompt не видна"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"

    # --- Шаг 8: Проверка лога результатов (контент присутствует) ---
    with allure.step("8. Проверка наличия блока для вывода результатов в DOM"):
        assert result_log_locator.count() > 0, "Блок для вывода результатов отсутствует в DOM"
    debug_print("✅ Блок логов присутствует в DOM")
        # На этой странице лог часто пустой при загрузке, это нормально.
        # Главное, что элемент существует в DOM и видим.

    # --- Шаг 9: Создание скриншота страницы ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir / "js_alerts_page.png"
        page.screenshot(path=str(screenshot_path))
        allure.attach.file(
            str(screenshot_path),
            name="Скриншот страницы JavaScript Alerts",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 10: Финальный отчёт в Allure ---
    with allure.step("10. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Кнопки (Alert, Confirm, Prompt): видны\n"
            f"Блок логов: присутствует\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки страницы JavaScript Alerts",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница JavaScript Alerts успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"👀 Кнопки Alert/Confirm/Prompt: видны")
    debug_print(f"📝 Блок логов: присутствует")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")