# tests/ui/test_sort_data_tab_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.sort_data_tab_page import SortDataTabPageElms

@allure.feature("Sortable Data Tables")
@allure.story("Проверка сортировки и структуры таблиц")
@allure.title("Тест: Сортировка таблиц и работа с данными")
def test_sortable_data_tables(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SORTDATA)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SortDataTabPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/data_tables")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка заголовков примеров
    assert page.locator(elms.EXAMPLE_1_HEADER).is_visible(), "Заголовок примера 1 не виден"
    assert page.locator(elms.EXAMPLE_2_HEADER).is_visible(), "Заголовок примера 2 не виден"

    # 4. Проверка наличия таблиц
    assert page.locator(elms.TABLE_1).is_visible(), "Таблица 1 не найдена"
    assert page.locator(elms.TABLE_2).is_visible(), "Таблица 2 не найдена"

    # 5. Сценарий: Сортировка таблицы 1 по фамилии (Last Name) по возрастанию
    page.click(elms.TABLE_1_LAST_NAME_HEADER)
    page.wait_for_timeout(1000)  # Ждём применения сортировки

    # Проверяем порядок строк после сортировки
    rows = page.locator(elms.TABLE_1_ROWS)
    row_texts = [row.text_content() for row in rows.all()]

    # Ожидаемый порядок после сортировки по фамилии: Bach, Conway, Doe, Smith
    expected_order = ["Bach", "Conway", "Doe", "Smith"]
    actual_order = [row.split("\n")[0] for row in row_texts]  # Берём первую ячейку (фамилия)

    assert actual_order == expected_order, f"Сортировка по фамилии некорректна. Ожидалось: {expected_order}, получено: {actual_order}"

    # 6. Сценарий: Сортировка таблицы 2 по сумме (Due) по убыванию
    page.click(elms.TABLE_2_DUE_HEADER)  # Первый клик — по возрастанию
    page.wait_for_timeout(1000)
    page.click(elms.TABLE_2_DUE_HEADER)  # Второй клик — по убыванию
    page.wait_for_timeout(1000)

    # Проверяем порядок по убыванию суммы: Doe ($100), Bach ($51), Smith & Conway ($50)
    due_values = [
        page.text_content(f"{elms.TABLE_2_ROW_DOE}//td[4]"),
        page.text_content(f"{elms.TABLE_2_ROW_BACH}//td[4]"),
        page.text_content(f"{elms.TABLE_2_ROW_SMITH}//td[4]")
    ]

    # Преобразуем в числа для сравнения
    numeric_values = [float(val.replace('$', '')) for val in due_values]
    assert numeric_values == [100.0, 51.0, 50.0], f"Сортировка по сумме некорректна: {numeric_values}"

    # 7. Проверка ссылок действий в строке Smith (таблица 1)
    edit_link = page.locator(f"{elms.TABLE_1_ROW_SMITH}{elms.EDIT_LINK}")
    delete_link = page.locator(f"{elms.TABLE_1_ROW_SMITH}{elms.DELETE_LINK}")

    assert edit_link.is_visible(), "Ссылка 'edit' в строке Smith не видна"
    assert delete_link.is_visible(), "Ссылка 'delete' в строке Smith не видна"

    # 8. Проверка конкретных данных в строке Smith (таблица 1)
    last_name = page.text_content(elms.TABLE_1_SMITH_LAST_NAME)
    first_name = page.text_content(elms.TABLE_1_SMITH_FIRST_NAME)
    email = page.text_content(elms.TABLE_1_SMITH_EMAIL)

    assert last_name == "Smith", f"Некорректная фамилия: {last_name}"
    assert first_name == "John", f"Некорректное имя: {first_name}"
    assert email == "jsmith@gmail.com", f"Некорректный email: {email}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 9. Фиксация результата
    allure.attach(
        f"Таблица 1 отсортирована по фамилии: {actual_order}\n"
        f"Таблица 2 отсортирована по сумме: {numeric_values}\n"
        f"Ссылки действий ('edit', 'delete') доступны\n"
        f"Данные строки Smith корректны: {last_name}, {first_name}, {email}",
        name="Детали проверки Sortable Data Tables",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/sort_data_tab_page.png")
    allure.attach.file(
        "./screenshots/sort_data_tab_page.png",
        name="Sortable Data Tables Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )