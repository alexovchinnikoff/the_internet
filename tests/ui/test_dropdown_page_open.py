# tests/ui/test_dropdown_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dropdown_page import DropDownPageElms, DropDownPage


@allure.feature("Dropdown")
@allure.story("Проверка работы нативного выпадающего списка")
@allure.title("Тест: Выбор опции в нативном Dropdown")
def test_native_dropdown_selection(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_DROPDOWN)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = DynaContPageElms()

    # 1. Переход на страницу
    page.goto(DropDownPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка
    assert page.locator(elms.HEADER).is_visible(), "Заголовок не виден"

    # 3. Получаем сам элемент select
    dropdown = page.locator(elms.DROPDOWN_SELECT)

    # 4. Проверяем, что он виден и включен
    assert dropdown.is_visible(), "Выпадающий список не виден"
    assert dropdown.is_enabled(), "Выпадающий список должен быть активен"

    # 5. Проверяем начальное состояние (по умолчанию выбрана заглушка)
    # В DOM это выглядит как: <option value="" disabled="disabled" selected="selected">
    assert dropdown.input_value() == "", "По умолчанию должно быть пустое значение"

    # 6. Выбираем опцию 1 (по значению '1')
    # Это самый надежный способ для нативных селектов
    dropdown.select_option(value="1")

    # 7. Проверяем, что значение изменилось
    assert dropdown.input_value() == "1", "Значение не изменилось на '1'"

    # 8. Проверяем, что текст опции соответствует
    # input_value() возвращает value, а не текст. Для текста нужно искать option
    option_text = page.locator(elms.OPTION_TEXT_1).inner_text()
    assert "Option 1" in option_text, "Текст опции не соответствует"

    # 9. Выбираем опцию 2 (можно по тексту)
    dropdown.select_option(label="Option 2")
    assert dropdown.input_value() == "2", "Значение не изменилось на '2'"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 10. Отчет
    allure.attach(
        f"URL: {page.url}\n"
        f"Выбрано значение: {dropdown.input_value()}\n"
        f"Текст опции: {page.locator(elms.OPTION_TEXT_2).inner_text()}",
        name="Детали проверки Dropdown",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/dropdown_page.png")
    allure.attach.file(
        "./screenshots/dropdown_page.png",
        name="Dropdown Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )