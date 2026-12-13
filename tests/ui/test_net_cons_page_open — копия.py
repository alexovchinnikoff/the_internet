# tests/ui/test_nested_frames_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.network_console_page import NetworkConsolePageElms

@allure.feature("Network & Console")
@allure.story("Проверка взаимодействия с кнопками и логами событий")
@allure.title("Тест: Эмуляция действий и проверка лога событий")
def test_network_console_actions(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_NETCONS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = NetworkConsolePageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/network_console")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Сценарий: Fetch JSON
    page.click(elms.FETCH_JSON_BTN)
    # Ждём появления записи в логе
    page.wait_for_selector(elms.EVENT_LOG_FETCH_JSON, state="visible")
    assert page.locator(elms.EVENT_LOG_FETCH_JSON).is_visible(), "Запись о fetch JSON не появилась"

    # 4. Сценарий: Fetch Error (500)
    page.click(elms.FETCH_ERROR_BTN)
    page.wait_for_selector(elms.EVENT_LOG_FETCH_ERROR, state="visible")
    assert page.locator(elms.EVENT_LOG_FETCH_ERROR).is_visible(), "Запись о fetch error не появилась"

    # 5. Сценарий: Log to Console
    page.click(elms.LOG_CONSOLE_BTN)
    page.wait_for_selector(elms.EVENT_LOG_LOG_CONSOLE, state="visible")
    assert page.locator(elms.EVENT_LOG_LOG_CONSOLE).is_visible(), "Запись о логах консоли не появилась"

    # 6. Сценарий: Throw Error
    page.click(elms.THROW_ERROR_BTN)
    page.wait_for_selector(elms.EVENT_LOG_THROW_ERROR, state="visible")
    assert page.locator(elms.EVENT_LOG_THROW_ERROR).is_visible(), "Запись об ошибке не появилась"

    # 7. Сценарий: CSP Violation
    page.click(elms.CSP_VIOLATION_BTN)
    page.wait_for_selector(elms.EVENT_LOG_CSP_VIOLATION, state="visible")
    assert page.locator(elms.EVENT_LOG_CSP_VIOLATION).is_visible(), "Запись о CSP нарушении не появилась"

    # 8. Проверка общего списка логов
    all_logs = page.locator(elms.EVENT_LOG_ITEMS).count()
    assert all_logs >= 5, f"Ожидается минимум 5 записей в логе, найдено: {all_logs}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 9. Фиксация результата
    allure.attach(
        f"Всего записей в логе: {all_logs}\n"
        f"Все сценарии выполнены успешно",
        name="Детали проверки Network & Console",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/network_console_page.png")
    allure.attach.file(
        "./screenshots/network_console_page.png",
        name="Network & Console Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )