# tests/ui/test_add_elm_after_delete_one.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.add_remove_page import AddRemovePageElms


@allure.feature("Управление элементами интерфейса")
@allure.story("Проверка добавления элемента после удаления")
@allure.title("Тест: Добавление элемента после удаления предыдущего")
@allure.description(
    "Тест проверяет сценарий: "
    "1. Переход на страницу Add/Remove Elements; "
    "2. Добавление элемента; "
    "3. Удаление этого элемента; "
    "4. Добавление нового элемента; "
    "5. Валидация состояния интерфейса после всех действий."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_add_elm_after_delete_one(page: Page):
    # Инициализируем класс User
    user = User(page)

    with allure.step("1. Переход на главную страницу и навигация к Add/Remove Elements"):
        user.open_page(MainPage.url)
        user.wait_sec(1)
        user.click_element(MainPageElms.LINK_ADDREMOVEELMS)
        user.wait_sec(1)

    with allure.step("2. Инициализация локаторов страницы"):
        elms = AddRemovePageElms()
        page_header = page.locator(elms.HEADER)
        add_button = page.locator(elms.ADD_BUTTON)
        delete_buttons = page.locator(elms.DELETE_BUTTONS)

    with allure.step("3. Добавление первого элемента и его удаление"):
        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

        # Клик по появившейся кнопке удаления
        user.click_element(elms.DELETE_BUTTONS)
        user.wait_sec(1)

    with allure.step("4. Добавление второго элемента (после очистки)"):
        user.click_element(elms.ADD_BUTTON)
        user.wait_sec(1)

    with allure.step("5. Проверка финального состояния интерфейса"):
        # Проверяем URL (с учетом возможного слэша в конце)
        assert "/add_remove_elements" in page.url, "Неверный URL страницы"

        # Проверяем видимость и количество элементов
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert add_button.is_visible(), "Кнопка 'Add Element' не видна"
        assert add_button.count() == 1, "Количество кнопок 'Add Element' не соответствует ожидаемому (должно быть 1)"

        # После добавления второго элемента должна быть видна 1 кнопка Delete
        assert delete_buttons.is_visible(), "Кнопка 'Delete' не видна после добавления элемента"
        assert delete_buttons.count() == 1, "Количество кнопок 'Delete' не соответствует ожидаемому (должно быть 1)"

    with allure.step("6. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/add_elm_after_delete_one_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчету Allure
        allure.attach.file(screenshot_path, name="add_elm_after_delete_one_screenshot",
                           attachment_type=allure.attachment_type.PNG)

        # Формируем текстовый отчет вместо print
        report_text = (
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Кнопок Add: {add_button.count()}\n"
            f"Кнопок Delete: {delete_buttons.count()}"
        )

        # Прикрепляем текст к отчету Allure
        allure.attach(report_text, name="Детали состояния страницы", attachment_type=allure.attachment_type.TEXT)
