# tests/ui/test_adv_ifr_sandbox_button_press.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms


@allure.feature("Работа с iframe: sandboxed")
@allure.story("Проверка изменения состояния кнопки в sandboxed iframe")
@allure.title("Тест: Нажатие кнопки в sandboxed iframe и смена её состояния")
@allure.description(
    "Проверяет: "
    "1) переход на страницу Advanced Iframes; "
    "2) наличие кнопки 'Send a message' в sandboxed iframe; "
    "3) нажатие кнопки и смену её состояния на 'Message sent'; "
    "4) фиксацию результата в отчёте."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_sandbox_button_press(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")  # Надёжное ожидание загрузки
        user.click_element(MainPageElms.LINK_ADVIFR)
        page.wait_for_load_state("networkidle")  # Ждём загрузки после перехода

    with allure.step("2. Инициализация локаторов страницы"):
        elms = AdvIfrPageElms()

        # Локатор заголовка страницы
        header_locator = page.locator(elms.HEADER)

        # Работа с sandboxed iframe
        sandboxed_frame = page.frame_locator(elms.FRAME_SANDBOXED)

        # Локаторы кнопок внутри iframe
        sb_btn_off_locator = sandboxed_frame.locator(elms.BUTTON_OFF)  # Кнопка 'Send a message'
        sb_btn_on_locator = sandboxed_frame.locator(elms.BUTTON_ON)     # Кнопка 'Message sent'

    with allure.step("3. Проверка начального состояния страницы"):
        assert "/iframes_advanced" in page.url, "Неверный URL — не перешли на страницу Advanced Iframes"

        # Проверяем видимость заголовка
        assert header_locator.is_visible(), "Заголовок страницы 'Advanced Iframes' не виден"

        # Убеждаемся, что кнопка 'Send a message' видна и существует
        assert sb_btn_off_locator.is_visible(), "Кнопка 'Send a message' не видна в sandboxed iframe"
        assert sb_btn_off_locator.count() == 1, f"Ожидалась ровно одна кнопка 'Send a message', но найдено: {sb_btn_off_locator.count()}"

        # На этом этапе кнопки 'Message sent' быть не должно
        assert sb_btn_on_locator.count() == 0, "Кнопка 'Message sent' уже присутствует до нажатия"

    with allure.step("4. Нажатие кнопки 'Send a message'"):
        # Кликаем по кнопке — она должна изменить состояние
        sb_btn_off_locator.click()

        # Ждём, пока iframe обновит состояние (кнопка сменится)
        page.wait_for_timeout(1000)  # Короткая пауза для стабилизации интерфейса

        # Проверяем, что состояние изменилось:
        # — появилась кнопка 'Message sent';
        # — исчезла кнопка 'Send a message'.
        assert sb_btn_on_locator.is_visible(), "Кнопка 'Message sent' не появилась после клика"
        assert sb_btn_on_locator.count() == 1, "После клика должна появиться ровно одна кнопка 'Message sent'"
        assert sb_btn_off_locator.count() == 0, "Кнопка 'Send a message' должна исчезнуть после клика, но осталась"

    with allure.step("5. Фиксация результата (скриншот)"):
        screenshot_path = "./screenshots/adv_ifr_sandbox_press_button_screenshot.png"  # Относительный путь
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="adv_ifr_sandbox_press_button_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        # Добавляем детали в отчёт Allure
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Кнопка 'Send a message' до клика: {sb_btn_off_locator.count()}\n"
            f"Кнопка 'Message sent' после клика: {sb_btn_on_locator.count()}\n",
            name="Детали состояния кнопок",
            attachment_type=allure.attachment_type.TEXT
        )