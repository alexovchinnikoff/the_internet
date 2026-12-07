# tests/ui/test_adv_shadDOM_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_shad_DOM_page import AdvShadDOMPageElms


@allure.feature("Добавление и удаление элементов")
@allure.story("Проверка функционала добавления и удаления кнопок")
@allure.title("Тест: Добавление и удаление элементов на странице Add/Remove")
@allure.description("Проверяет переход на страницу, наличие элементов, добавление кнопки и её последующее удаление.")
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_shad_DOM_filled(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_ADVSHADDOM)
        user.wait_sec(1)

    with allure.step("2. Работа с вложенными Shadow DOM через .content()"):
        elms = AdvShadDOMPageElms()
        text_locator = page.locator(elms.AFTER_CLICK)
        button_locator = page.locator(elms.CARD_BUTTON)

    with allure.step("3. Проверка начального состояния страницы"):
        assert "/shadowdom_advanced" in page.url, "Неверный URL страницы"

    with allure.step("4. Добавление элемента (кнопка Delete)"):
        button_locator.click()
        user.wait_sec(1)
        assert text_locator.is_visible(), "Подпись после клика не появилась"
    with allure.step("6. Фиксация результата (Скриншот)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/adv_shad_DOM_filled_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="adv_shad_DOM_filled_screenshot", attachment_type=allure.attachment_type.PNG)

        # Добавляем текстовую информацию в отчет вместо print
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {text_locator.inner_text()}\n"
            f"Кнопок Add: {button_locator.count()}\n"
            f"Кнопок Delete: {button_locator.count()}",
            name="Детали состояния",
            attachment_type=allure.attachment_type.TEXT
        )
