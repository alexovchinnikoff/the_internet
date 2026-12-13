# tests/ui/test_nested_frames_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.native_dialog_page import NatDialPageElms

@allure.feature("Native Dialog")
@allure.story("Работа с HTML-диалогами (<dialog>)")
@allure.title("Тест: Открытие и закрытие модального и немодального диалогов")
def test_native_dialogs(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_NATDIAL)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = NatDialPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/dialog")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    assert page.text_content(elms.RESULT_TEXT) == "No dialog opened yet", \
        "Некорректный начальный текст результата"

    # 4. Сценарий: Открытие и закрытие модального диалога
    page.click(elms.OPEN_MODAL_BTN)
    assert page.locator(elms.MODAL_DIALOG).is_visible(), "Модальный диалог не открылся"
    assert page.locator(elms.MODAL_TITLE).is_visible(), "Заголовок модального диалога не виден"

    # Вводим имя в модальном диалоге
    page.fill(elms.MODAL_NAME_INPUT, "Test User")
    page.click(elms.MODAL_CONFIRM_BTN)

    # Проверяем результат после закрытия модального диалога
    page.wait_for_timeout(500)  # Даём время на обновление текста
    result_text = page.text_content(elms.RESULT_TEXT)
    assert "Test User" in result_text, f"Некорректный результат после модального диалога: {result_text}"

    # 5. Сценарий: Открытие и закрытие немодального диалога
    page.click(elms.OPEN_NON_MODAL_BTN)
    assert page.locator(elms.NON_MODAL_DIALOG).is_visible(), "Немодальный диалог не открылся"
    assert page.locator(elms.NON_MODAL_TITLE).is_visible(), "Заголовок немодального диалога не виден"

    page.click(elms.NON_MODAL_CLOSE_BTN)
    page.wait_for_timeout(500)
    result_text = page.text_content(elms.RESULT_TEXT)
    assert "Non-modal dialog closed" in result_text, \
        f"Некорректный результат после немодального диалога: {result_text}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"Результат модального диалога: {result_text}\n"
        f"Все сценарии пройдены успешно",
        name="Детали проверки Native Dialog",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/native_dialog_page.png")
    allure.attach.file(
        "./screenshots/native_dialog_page.png",
        name="Native Dialog Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )