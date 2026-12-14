# tests/ui/test_large_deep_dom_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.large_deep_dom_page import LargeDeepDomPageElms, LargeDeepDomPage


@allure.feature("Large & Deep DOM")
@allure.story("Проверка работы с большими и глубоко вложенными DOM-структурами")
@allure.title("Тест: Навигация и поиск в сложных структурах")
def test_large_deep_dom_scenarios(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_LARGEDEEPDOM)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = LargeDeepDomPageElms()

    # 1. Переход на страницу
    page.goto(LargeDeepDomPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Описание не видно"

    # 3. Сценарий: Поиск глубоко вложенного элемента
    # Важно: не пытайтесь искать через цепочку из 50 div.
    # Используйте прямой поиск по ID или относительно ближайшего известного контейнера.
    target = page.locator(elms.NO_SIBLINGS_TARGET)
    assert target.is_visible(), "Целевой элемент в глубокой вложенности не найден"
    assert target.inner_text() == "No siblings", "Неверный текст в целевом элементе"

    # 4. Сценарий: Работа с большим количеством siblings
    # Проверяем, что мы можем быстро найти конкретный элемент среди множества
    sibling_1_1 = page.locator(elms.SIBLING_1_1)
    assert sibling_1_1.is_visible(), "Элемент sibling-1.1 не найден"
    assert sibling_1_1.inner_text() == "1.1", "Неверный текст в sibling-1.1"

    # Проверка поиска по тексту (более гибкий подход)
    # Заменяем плейсхолдер в локаторе
    sibling_locator_text = elms.SIBLING_BY_TEXT.replace("{text}", "2.1")
    sibling_2_1 = page.locator(sibling_locator_text)
    assert sibling_2_1.is_visible(), "Элемент sibling-2.1 не найден по тексту"

    # 5. Сценарий: Работа с большой таблицей
    table = page.locator(elms.LARGE_TABLE)
    assert table.is_visible(), "Таблица не видна"

    # Подсчет строк (должно быть 50)
    row_count = page.locator("//tr[contains(@class, 'row-')]").count()
    assert row_count == 50, f"Ожидается 50 строк, найдено: {row_count}"

    # Поиск конкретной ячейки (например, 1.1)
    cell_locator_text = elms.TABLE_CELL_BY_TEXT.replace("{text}", "1.1")
    cell = page.locator(cell_locator_text)
    assert cell.is_visible(), "Ячейка с текстом '1.1' не найдена"

    # Поиск по координатам (Row 1, Column 1)
    cell_coords_locator = elms.TABLE_CELL_BY_COORDS.replace("{row}", "1").replace("{col}", "1")
    cell_coords = page.locator(cell_coords_locator)
    assert cell_coords.is_visible(), "Ячейка по координатам (1,1) не найдена"
    assert cell_coords.inner_text() == "1.1", "Неверный текст в ячейке (1,1)"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Количество строк в таблице: {row_count}\n"
        f"Статус теста: УСПЕХ (все сценарии пройдены)",
        name="Детали проверки Large & Deep DOM",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/large_deep_dom_page.png")
    allure.attach.file(
        "./screenshots/large_deep_dom_page.png",
        name="Large & Deep DOM Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )