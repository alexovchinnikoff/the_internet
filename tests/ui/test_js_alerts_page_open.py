# tests/ui/test_js_alerts_page_open.py

import allure
from playwright.sync_api import Page, Dialog
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_alerts_page import JsAlertsPageElms, JsAlertsPage

@allure.feature("JavaScript Alerts")
@allure.story("Базовая проверка страницы JavaScript Alerts и обработка диалогов")
@allure.title("Тест: Открытие страницы JavaScript Alerts и валидация контента")
@allure.description(
    "Проверяет переход на страницу JavaScript Alerts через меню, корректность URL, "
    "видимость ключевых элементов и базовую работу с JS‑диалогами (Alert, Confirm, Prompt)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_js_alerts_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу JavaScript Alerts через меню ---
    with allure.step("2. Переход на страницу JavaScript Alerts через меню"):
        user.click_element(MainPageElms.LINK_JSALERTS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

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
        header_locator.wait_for(state="visible", timeout=5000)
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

    # --- Шаг 8: Сценарий — обработка Alert ---
    with allure.step("8. Сценарий 1: Обработка JS Alert"):
        def handle_alert(dialog: Dialog):
            dialog.accept()  # Нажимаем "OK"

        page.once("dialog", handle_alert)
        btn_alert_locator.click()
        result_log_locator.wait_for(state="visible", timeout=5000)
        alert_result = result_log_locator.inner_text()
        assert "You successfully clicked an alert" in alert_result, \
            f"Ожидаемый текст не найден в логе Alert: {alert_result}"

    # --- Шаг 9: Сценарий — обработка Confirm (Cancel) ---
    with allure.step("9. Сценарий 2: Обработка JS Confirm (Cancel)"):
        def handle_confirm_cancel(dialog: Dialog):
            dialog.dismiss()  # Нажимаем "Cancel"

        page.once("dialog", handle_confirm_cancel)
        btn_confirm_locator.click()
        result_log_locator.wait_for(state="visible", timeout=5000)
        confirm_cancel_result = result_log_locator.inner_text()
        assert "You clicked: Cancel" in confirm_cancel_result, \
            f"Ожидаемый текст не найден в логе Confirm (Cancel): {confirm_cancel_result}"

    # --- Шаг 10: Сценарий — обработка Confirm (OK) ---
    with allure.step("10. Сценарий 3: Обработка JS Confirm (OK)"):
        def handle_confirm_ok(dialog: Dialog):
            dialog.accept()  # Нажимаем "OK"

        page.once("dialog", handle_confirm_ok)
        btn_confirm_locator.click()
        result_log_locator.wait_for(state="visible", timeout=5000)
        confirm_ok_result = result_log_locator.inner_text()
        assert "You clicked: Ok" in confirm_ok_result, \
            f"Ожидаемый текст не найден в логе Confirm (OK): {confirm_ok_result}"

    # --- Шаг 11: Сценарий — обработка Prompt ---
    with allure.step("11. Сценарий 4: Обработка JS Prompt"):
        def handle_prompt(dialog: Dialog):
            dialog.accept("Test Input")  # Вводим текст и нажимаем OK

        page.once("dialog", handle_prompt)
        btn_prompt_locator.click()
        result_log_locator.wait_for(state="visible", timeout=5000)
        prompt_result = result_log_locator.inner_text()
        assert "You entered: Test Input" in prompt_result, \
            f"Ожидаемый текст не найден в логе Prompt: {prompt_result}"

    # --- Шаг 12: Фиксация визуального состояния (Скриншот) ---
    with allure.step("12. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"js_alerts_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы JavaScript Alerts",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 13: Финальный отчёт в Allure ---
    with allure.step("13. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Сценарий Alert: ✅\n"
            f"Сценарий Confirm (Cancel): ✅\n"
            f"Сценарий Confirm (OK): ✅\n"
            f"Сценарий Prompt: ✅\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки JavaScript Alerts",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница JavaScript Alerts успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📝 Результат Alert: {alert_result}")
    debug_print(f"📝 Результат Confirm (Cancel): {confirm_cancel_result}")
    debug_print(f"📝 Результат Confirm (OK): {confirm_ok_result}")
    debug_print(f"📝 Результат Prompt: {prompt_result}")
    debug_print(f"👀 Вспомогательные элементы: все видны")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все сценарии пройдены")