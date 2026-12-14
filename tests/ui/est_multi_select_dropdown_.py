# tests/ui/test_multi_window_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.multi_select_dropdown_page import MultipleSelectDropdownPageElms

@allure.feature("Multiple Select Dropdown List")
@allure.story("Работа с выпадающим списком с множественным выбором")
@allure.title("Тест: Множественный выбор в выпадающем списке")
def test_multiple_select_dropdown(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_MULTISELDROP)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = MultipleSelectDropdownPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/multiple_select")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка наличия всех опций
    options = [elms.OPTION_1, elms.OPTION_2, elms.OPTION_3, elms.OPTION_4]
    for option in options:
        assert page.locator(option).is_visible(), f"Опция не видна: {option}"

    # 4. Выбор отдельных опций
    page.select_option(elms.MULTIPLE_DROPDOWN, "1")  # Выбираем Option 1
    assert page.locator(elms.OPTION_1).has_attribute("selected"), "Option 1 не выбрана"

    page.select_option(elms.MULTIPLE_DROPDOWN, ["1", "2"])  # Выбираем Option 1 и 2
    assert page.locator(elms.OPTION_1).has_attribute("selected"), "Option 1 не выбрана"
    assert page.locator(elms.OPTION_2).has_attribute("selected"), "Option 2 не выбрана"

    # 5. Выбор диапазона с Shift
    page.click(elms.OPTION_1)  # Кликаем на Option 1
    page.press(elms.MULTIPLE_DROPDOWN, "Shift")  # Зажимаем Shift
    page.click(elms.OPTION_3)  # Кликаем на Option 3 — должны выбрать 1, 2, 3
    page.press(elms.MULTIPLE_DROPDOWN, "Escape")  # Отпускаем Shift

    assert page.locator(elms.OPTION_1).has_attribute("selected"), "Option 1 не выбрана после Shift"
    assert page.locator(elms.OPTION_2).has_attribute("selected"), "Option 2 не выбрана после Shift"
    assert page.locator(elms.OPTION_3).has_attribute("selected"), "Option 3 не выбрана после Shift"

    # 6. Выбор нескольких несмежных опций с Ctrl
    page.click(elms.OPTION_1)  # Выбираем Option 1
    page.press(elms.MULTIPLE_DROPDOWN, "Control")  # Зажимаем Ctrl
    page.click(elms.OPTION_4)  # Выбираем Option 4
    page.press(elms.MULTIPLE_DROPDOWN, "Escape")  # Отпускаем Ctrl

    assert page.locator(elms.OPTION_1).has_attribute("selected"), "Option 1 не выбрана после Ctrl"
    assert page.locator(elms.OPTION_4).has_attribute("selected"), "Option 4 не выбрана после Ctrl"

    # 7. Сброс выбора
    page.select_option(elms.MULTIPLE_DROPDOWN, "")  # Сбрасываем выбор
    for option in options:
        assert not page.locator(option).has_attribute("selected"), f"Опция всё ещё выбрана: {option}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 8. Фиксация результата
    allure.attach(
        f"Всего опций: 4\n"
        f"Проверены сценарии: одиночный выбор, диапазон (Shift), несмежные (Ctrl), сброс\n"
        f"Все опции доступны и корректно реагируют на выбор",
        name="Детали проверки Multiple Select Dropdown",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/multiple_select_dropdown_page.png")
    allure.attach.file(
        "./screenshots/multiple_select_dropdown_page.png",
        name="Multiple Select Dropdown Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )