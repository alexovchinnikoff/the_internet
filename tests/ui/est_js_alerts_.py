# tests/ui/test_js_alerts_page_open.py
import allure
from playwright.sync_api import Page, Dialog
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_alerts_page import JsAlertsPageElms, JsAlertsPage


@allure.feature("JavaScript Alerts")
@allure.story("Проверка обработки JS-диалогов")
@allure.title("Тест: Alert, Confirm и Prompt")
def test_js_alerts_handling(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_JSALERTS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = JsAlertsPageElms()

    # 1. Переход на страницу
    page.goto(JsAlertsPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # --- Сценарий 1: Проверка Alert ---
    with allure.step("Сценарий 1: Обработка JS Alert"):
        # Подписываемся на диалоги (сработает один раз для этого шага)
        def handle_alert(dialog: Dialog):
            dialog.accept()  # Нажимаем "OK"

        page.once("dialog", handle_alert)

        # Нажимаем кнопку
        page.locator(elms.BTN_JS_ALERT).click()

        # Ждем появления текста в логе
        page.locator(elms.RESULT_LOG).wait_for(state="visible", timeout=5000)
        assert "You successfully clicked an alert" in page.locator(elms.RESULT_LOG).inner_text()

    # --- Сценарий 2: Проверка Confirm (Cancel) ---
    with allure.step("Сценарий 2: Обработка JS Confirm (Cancel)"):
        def handle_confirm_cancel(dialog: Dialog):
            dialog.dismiss()  # Нажимаем "Cancel"

        page.once("dialog", handle_confirm_cancel)
        page.locator(elms.BTN_JS_CONFIRM).click()

        page.locator(elms.RESULT_LOG).wait_for(state="visible", timeout=5000)
        assert "You clicked: Cancel" in page.locator(elms.RESULT_LOG).inner_text()

    # --- Сценарий 3: Проверка Confirm (OK) ---
    with allure.step("Сценарий 3: Обработка JS Confirm (OK)"):
        def handle_confirm_ok(dialog: Dialog):
            dialog.accept()  # Нажимаем "OK"

        page.once("dialog", handle_confirm_ok)
        page.locator(elms.BTN_JS_CONFIRM).click()

        page.locator(elms.RESULT_LOG).wait_for(state="visible", timeout=5000)
        assert "You clicked: Ok" in page.locator(elms.RESULT_LOG).inner_text()

    # --- Сценарий 4: Проверка Prompt ---
    with allure.step("Сценарий 4: Обработка JS Prompt"):
        def handle_prompt(dialog: Dialog):
            dialog.accept("Test Input")  # Вводим текст и нажимаем OK

        page.once("dialog", handle_prompt)
        page.locator(elms.BTN_JS_PROMPT).click()

        page.locator(elms.RESULT_LOG).wait_for(state="visible", timeout=5000)
        assert "You entered: Test Input" in page.locator(elms.RESULT_LOG).inner_text()

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 3. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (все диалоги обработаны)",
        name="Детали проверки JS Alerts",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/js_alerts_page.png")
    allure.attach.file(
        "./screenshots/js_alerts_page.png",
        name="JS Alerts Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )