# tests/ui/test_adv_ifr_shadow_click.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms


@allure.feature("Работа с iframe в Shadow DOM")
@allure.story("Клик по кнопке внутри iframe")
@allure.title("Тест: Клик по кнопке в iframe (через готовый локатор)")
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_shadow_click(page: Page):
    user = User(page)
    elms = AdvIfrPageElms()

    with allure.step("1. Переход на страницу Advanced Iframes"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")
        user.click_element(MainPageElms.LINK_ADVIFR)
        page.wait_for_load_state("networkidle")

    with allure.step("2. Инициализация контекста iframe и локатора кнопки"):
        # Получаем контекст iframe по ID (это работает, даже если iframe внутри Shadow DOM)
        shadow_frame = page.frame_locator("#shadow-frame")

        # Ищем кнопку ВНУТРИ этого контекста
        # через shadow_frame.locator(...), а не через page.locator(...)
        button_off_locator = shadow_frame.locator(elms.BUTTON_OFF)
        button_on_locator = shadow_frame.locator(elms.BUTTON_ON)

    with allure.step("3. Проверка наличия и видимости кнопки"):
        # Сначала убеждаемся, что сам iframe существует в DOM
        assert page.locator("#shadow-frame").count() > 0, "Iframe #shadow-frame не найден в DOM"

        # Ждём появления кнопки внутри iframe
        try:
            button_off_locator.wait_for(state="visible", timeout=5000)
        except Exception:
            assert False, "Кнопка не появилась внутри iframe. Проверь локатор или наличие кнопки на странице."

        assert button_off_locator.is_visible(), "Кнопка есть в DOM, но не видна пользователю"

    with allure.step("4. Нажатие на кнопку"):
        btn_text = button_off_locator.inner_text()
        print(f"Кликаем по кнопке: '{btn_text}'")

        button_off_locator.click()

        # Пауза нужна только если страница должна успеть обновиться визуально
        page.wait_for_timeout(500)

        # Опционально: проверить, что кнопка изменила состояние (текст, класс и т.д.)
        assert button_on_locator.is_visible(), "Кнопка есть в DOM, но не видна пользователю"

    with allure.step("5. Фиксация результата"):
        screenshot_path = "./screenshots/adv_ifr_shadow_click_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="shadow_click_result", attachment_type=allure.attachment_type.PNG)

        allure.attach(
            f"URL: {page.url}\n"
            f"Текст кнопки: {btn_text}\n"
            f"Клик выполнен успешно",
            name="Детали теста",
            attachment_type=allure.attachment_type.TEXT
        )