# tests/ui/test_adv_ifr_srcdoc_input.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.adv_ifr_page import AdvIfrPageElms


@allure.feature("Работа с iframe: srcdoc")
@allure.story("Проверка ввода текста в поле внутри srcdoc iframe")
@allure.title("Тест: Ввод текста в поле srcdoc iframe и проверка значения")
@allure.description(
    "Проверяет: "
    "1) переход на страницу Advanced Iframes; "
    "2) наличие поля ввода внутри srcdoc iframe; "
    "3) ввод текста в поле; "
    "4) корректность введенного значения; "
    "5) фиксацию результата в отчёте."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_adv_ifr_srcdoc_input(page: Page):
    # Инициализация объекта User
    user = User(page)

    with allure.step("1. Переход на страницу Advanced Iframes"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")
        user.click_element(MainPageElms.LINK_ADVIFR)
        page.wait_for_load_state("networkidle")

    with allure.step("2. Инициализация локаторов"):
        elms = AdvIfrPageElms()

        # Заголовок страницы (для отчёта)
        header_locator = page.locator(elms.HEADER)

        # Получаем контекст srcdoc iframe
        srcdoc_frame = page.frame_locator(elms.FRAME_SRCDOC)

        # Локаторы элементов внутри iframe
        # Используем ID для максимальной стабильности
        input_field = srcdoc_frame.locator(elms.SRCDOC_INPUT)
        text_element = srcdoc_frame.locator(elms.SRCDOC_TEXT)

    with allure.step("3. Проверка начального состояния"):
        assert "/iframes_advanced" in page.url, "Неверный URL страницы"
        assert header_locator.is_visible(), "Заголовок страницы не виден"

        # Проверяем, что поле ввода существует и видимо
        assert input_field.is_visible(), "Поле ввода внутри srcdoc iframe не видно"
        assert text_element.is_visible(), "Текст-подсказка внутри srcdoc iframe не виден"

        # Проверяем, что поле изначально пустое
        assert input_field.input_value() == "", "Поле ввода не должно содержать текста до начала теста"

    with allure.step("4. Ввод текста в поле"):
        test_text = "Hello from automation test!"
        input_field.fill(test_text)

        # Небольшая пауза для стабилизации (опционально, fill обычно синхронный)
        page.wait_for_timeout(500)

    with allure.step("5. Проверка введенного значения"):
        # Получаем текущее значение из поля
        current_value = input_field.input_value()

        assert current_value == test_text, f"Значение в поле не совпадает с ожидаемым. Ожидалось: '{test_text}', получено: '{current_value}'"

        # Дополнительная проверка через inner_text (если поле рендерит текст иначе)
        # Для input поля input_value() является основным источником истины
        assert len(current_value) > 0, "Поле ввода не должно быть пустым после заполнения"

    with allure.step("6. Фиксация результата (скриншот)"):
        screenshot_path = "./screenshots/adv_ifr_srcdoc_input_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="adv_ifr_srcdoc_input_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        # Добавляем детали в отчёт Allure
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Текст в поле ввода: '{current_value}'\n"
            f"Длина текста: {len(current_value)}",
            name="Детали проверки ввода",
            attachment_type=allure.attachment_type.TEXT
        )