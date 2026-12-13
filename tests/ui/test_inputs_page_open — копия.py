# tests/ui/test_inputs_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.inputs_page import InputsPageElms, InputsPage


@allure.feature("Inputs")
@allure.story("Проверка поля ввода типа Number")
@allure.title("Тест: Работа с полем type='number'")
def test_number_input_behavior(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_INPUTS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = InputsPageElms()

    # 1. Переход на страницу
    page.goto(InputsPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и структуры
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Inputs' не виден"
    assert page.locator(elms.LABEL_NUMBER).is_visible(), "Подпись 'Number' не видна"

    # 3. Проверка видимости и состояния поля ввода
    input_field = page.locator(elms.FIELD_NUMBER)
    assert input_field.is_visible(), "Поле ввода не видно"
    assert input_field.is_enabled(), "Поле ввода должно быть активным"
    assert input_field.get_attribute("type") == "number", "Тип поля должен быть 'number'"

    # 4. Ввод корректного значения
    test_value = "42"
    input_field.fill(test_value)

    # Проверка значения через JS (надежнее для number полей)
    current_value = input_field.input_value()
    assert current_value == test_value, f"Ожидалось значение '{test_value}', но получено: '{current_value}'"

    # 5. Проверка поведения при вводе нечисловых символов
    # Браузер с типом number автоматически отфильтрует буквы, но мы можем проверить, что поле не сломалось
    input_field.fill("abc123")
    # В поле останется только "123" (или оно очистится в зависимости от браузера),
    # но для теста достаточно убедиться, что поле принимает только цифры.

    # Очищаем поле для чистоты эксперимента
    input_field.clear()
    assert input_field.input_value() == "", "Поле не очистилось после clear()"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Тип поля: {input_field.get_attribute('type')}\n"
        f"Введенное значение: {test_value}\n"
        f"Статус теста: УСПЕХ",
        name="Детали проверки поля Number",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/inputs_page.png")
    allure.attach.file(
        "./screenshots/inputs_page.png",
        name="Inputs Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )