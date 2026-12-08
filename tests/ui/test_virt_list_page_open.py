# tests/ui/test_virt_list_page_open.py
import allure
from playwright.sync_api import Page
from pages.virt_list_page import VirtListPageElms

@allure.feature("Virtualized List")
@allure.story("Проверка работы виртуального списка")
@allure.title("Тест: Скролл и рендеринг строк в виртуальном списке")
def test_virtualized_list_behavior(page: Page):
    elms = VirtListPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/virtualized_list")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния списка
    initial_range = page.text_content(elms.RENDERED_RANGE)
    assert "Rows in the DOM: 1 to" in initial_range, f"Некорректный начальный диапазон: {initial_range}"
    assert "of 10000" in initial_range, f"Некорректное общее количество строк: {initial_range}"

    # 4. Сценарий: Скролл вниз и проверка нового диапазона
    viewport = page.locator(elms.VIEWPORT)
    viewport.evaluate("element => element.scrollTop = 500")  # Скроллим на 500px
    page.wait_for_timeout(500)  # Ждём перерисовки

    scrolled_range = page.text_content(elms.RENDERED_RANGE)
    assert "Rows in the DOM:" in scrolled_range, f"Диапазон не обновился после скролла: {scrolled_range}"
    assert "of 10000" in scrolled_range, f"Общее количество строк потеряно: {scrolled_range}"

    # 5. Сценарий: Попытка найти элемент, который находится далеко внизу (не отрендерен)
    # Элемент с индексом 9000 не будет в DOM, если мы не скроллили достаточно далеко
    far_row_locator = page.locator(elms.VIRTUAL_ROW_BY_INDEX.format(9000))
    assert not far_row_locator.is_visible(), "Элемент с индексом 9000 не должен быть виден без скролла"

    # 6. Сценарий: Скролл к нужному элементу и его проверка
    # Скроллим к элементу 9000
    viewport.evaluate("element => element.scrollTop = 270000")  # 9000 * 30px
    page.wait_for_timeout(500)

    far_row_after_scroll = page.locator(elms.VIRTUAL_ROW_BY_INDEX.format(9000))
    assert far_row_after_scroll.is_visible(), "Элемент с индексом 9000 не появился после скролла"
    assert far_row_after_scroll.text_content() == "Item 9000", f"Текст элемента некорректен: {far_row_after_scroll.text_content()}"

    # 7. Фиксация результата
    allure.attach(
        f"Начальный диапазон: {initial_range}\n"
        f"Диапазон после скролла: {scrolled_range}\n"
        f"Элемент 9000 до скролла: {'не найден' if not far_row_locator.is_visible() else 'найден'}\n"
        f"Элемент 9000 после скролла: {'найден' if far_row_after_scroll.is_visible() else 'не найден'}\n"
        f"Текст элемента 9000: {far_row_after_scroll.text_content()}",
        name="Детали проверки Virtualized List",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/virt_list_page.png")
    allure.attach.file(
        "./screenshots/virt_list_page.png",
        name="Virtualized List Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )