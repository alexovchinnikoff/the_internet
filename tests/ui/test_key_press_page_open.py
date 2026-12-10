# tests/ui/test_key_press_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.key_press_page import KeyPressPageElms, KeyPressPage


@allure.feature("Key Presses")
@allure.story("Проверка обработки нажатий клавиш")
@allure.title("Тест: Эмуляция нажатий клавиш")
def test_key_presses_handling(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_KEYPRESS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = KeyPressPageElms()

    # 1. Переход на страницу
    page.goto(KeyPressPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"

    # 3. Подготовка элементов
    input_field = page.locator(elms.INPUT_FIELD)
    result_log = page.locator(elms.RESULT_LOG)

    # 4. Проверка начального состояния
    assert input_field.is_visible(), "Поле ввода не видно"
    assert result_log.is_visible(), "Область результата не видна"
    assert result_log.inner_text() == "", "Поле результата не должно содержать текста до нажатия"

    # 5. Сценарий: Нажатие клавиши 'a'
    with allure.step("Сценарий 1: Нажатие клавиши 'a'"):
        input_field.click()  # Фокус на поле
        input_field.press("a")  # Эмуляция нажатия

        # Ждем обновления текста в логе
        result_log.wait_for(state="visible", timeout=5000)

        current_text = result_log.inner_text()
        assert "You entered: a" in current_text, f"Ожидалось 'You entered: a', но получено: {current_text}"

    # 6. Сценарий: Нажатие специальной клавиши (Enter)
    with allure.step("Сценарий 2: Нажатие клавиши Enter"):
        input_field.click()
        input_field.press("Enter")

        result_log.wait_for(state="visible", timeout=5000)

        current_text = result_log.inner_text()
        # В массиве keyboardMap для Enter стоит пустая строка, поэтому в логе будет просто "You entered: "
        assert "You entered:" in current_text, f"Ожидался текст про Enter, но получено: {current_text}"

    # 7. Сценарий: Очистка и ввод текста
    with allure.step("Сценарий 3: Ввод текста и очистка"):
        input_field.fill("Test")
        # Примечание: fill() тоже триггерит события, но здесь мы проверяем именно фокус и ввод

        input_field.clear()
        assert input_field.input_value() == "", "Поле не очистилось после clear()"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Последний текст в логе: {result_log.inner_text()}\n"
        f"Статус теста: УСПЕХ",
        name="Детали проверки Key Presses",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/key_press_page.png")
    allure.attach.file(
        "./screenshots/key_press_page.png",
        name="Key Presses Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )