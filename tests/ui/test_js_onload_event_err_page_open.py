# tests/ui/test_js_onload_event_err_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_onload_event_err_page import JsOnloadEventErrPageElms, JsOnloadEventErrPage

@allure.feature("JavaScript onload Error")
@allure.story("Проверка страницы с JS‑ошибкой при загрузке")
@allure.title("Тест: Обработка JS‑ошибки в onload")
def test_js_onload_error(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_JSONLOADEVENTERR)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = JsOnloadEventErrPageElms()

    # 1. Переход на страницу
    page.goto(JsOnloadEventErrPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка наличия описания ошибки
    content_locator = page.locator(elms.PAGE_CONTENT)
    assert content_locator.is_visible(), "Описание ошибки не видно"
    content_text = content_locator.inner_text()
    assert "JavaScript error in the onload event" in content_text, f"Ожидаемый текст не найден: {content_text}"

    # 3. Проверка возникновения JS‑ошибки
    # Подписываемся на событие page.on('console') для перехвата ошибок
    errors = []
    page.on("console", lambda msg: errors.append(msg) if msg.type == "error" else None)

    # Перезагружаем страницу, чтобы сгенерировать ошибку
    page.reload()
    page.wait_for_timeout(1000)  # Даём время для появления ошибки в консоли

    # Проверяем, что ошибка была зафиксирована
    assert len(errors) > 0, "JS‑ошибка в onload не была зафиксирована"
    error_text = errors[0].text
    assert "propertyThatDoesNotExist" in error_text, f"Ожидаемая ошибка не найдена: {error_text}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 4. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Описание ошибки: {content_text}\n"
        f"Текст JS‑ошибки: {error_text}\n"
        f"Статус теста: УСПЕХ (ошибка обнаружена)",
        name="Детали проверки JS onload error",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/js_onload_error_page.png")
    allure.attach.file(
        "./screenshots/js_onload_error_page.png",
        name="JS onload Error Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )