# tests/ui/test_adv_ifr_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms


@allure.feature("Добавление и удаление элементов")
@allure.story("Проверка функционала добавления и удаления кнопок")
@allure.title("Тест: Добавление и удаление элементов на странице Add/Remove")
@allure.description("Проверяет переход на страницу, наличие элементов, добавление кнопки и её последующее удаление.")
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_sandbox_press_button(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_ADVIFR)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов страницы Add/Remove"):
        elms = AdvIfrPageElms()
        header_locator = page.locator(elms.PAGE_HEADER)

        iframe = page.frame_locator(elms.IFRAME)
        sb_btn_on_locator = iframe.locator(elms.SB_BUTTON_ON)
        sb_btn_off_locator = iframe.locator(elms.SB_BUTTON_OFF)

    with allure.step("3. Проверка начального состояния страницы"):
        assert "/iframes_advanced" in page.url, "Неверный URL страницы"
        assert sb_btn_off_locator.count() == 1

    with allure.step("4. Нажатие кнопки"):
        sb_btn_off_locator.click(timeout=90000)  # прямой клик через Locator
        user.wait_sec(1)

        assert sb_btn_on_locator.count() == 1, "После клика должна появиться кнопка 'Message sent'"
        assert sb_btn_off_locator.count() == 0, "Кнопка 'Send a message' должна исчезнуть"

    with allure.step("6. Фиксация результата (Скриншот)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/adv_ifr_sandbox_press_button_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="adv_ifr_sandbox_press_button_screenshot", attachment_type=allure.attachment_type.PNG)

        # Добавляем текстовую информацию в отчет вместо print
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Кнопка после нажатия: {sb_btn_on_locator.count()}\n"
            f"Кнопок до нажатия: {sb_btn_off_locator.count()}",
            name="Детали состояния",
            attachment_type=allure.attachment_type.TEXT
        )
