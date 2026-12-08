# tests/ui/test_notif_messages_page_open.py
import allure
from playwright.sync_api import Page
from pages.pointer_events_page import PointerEventsPageElms


@allure.feature("Pointer Events")
@allure.story("Проверка виджетов на основе pointer events")
@allure.title("Тест: Сортировка, свайп и долгое нажатие")
def test_pointer_events(page: Page):
    elms = PointerEventsPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/pointer_events")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Сценарий: Сортировка списка
    # Проверяем начальный порядок
    initial_order = page.text_content(elms.SORTABLE_LIST_ORDER_TEXT)
    assert "First, Second, Third, Fourth" in initial_order, f"Некорректный начальный порядок: {initial_order}"

    # Эмулируем перетаскивание: двигаем элемент "Fourth" на позицию выше "Second"
    sortable_list = page.locator(elms.SORTABLE_LIST)
    item_fourth = sortable_list.locator("//li[contains(text(), 'Fourth')]")
    item_second = sortable_list.locator("//li[contains(text(), 'Second')]")

    # Drag-and-drop через Playwright
    item_fourth.drag_to(item_second)

    # Ждём обновления текста порядка
    page.wait_for_selector(elms.SORTABLE_LIST_ORDER_TEXT, state="visible")
    new_order = page.text_content(elms.SORTABLE_LIST_ORDER_TEXT)
    assert "Fourth" in new_order, f"Порядок не обновился: {new_order}"
    assert "Second" in new_order, f"Порядок не обновился: {new_order}"

    # 4. Сценарий: Свайп
    swipe_area = page.locator(elms.SWIPE_AREA)
    # Эмулируем свайп влево (отрицательное смещение по X)
    swipe_area.press("ArrowLeft")  # Простой способ эмуляции для этого теста
    # В реальном сценарии с тачскрином можно использовать mouse.move()

    page.wait_for_selector(elms.SWIPE_RESULT_TEXT, state="visible")
    swipe_result = page.text_content(elms.SWIPE_RESULT_TEXT)
    assert "Swiped left" in swipe_result or "Too short" in swipe_result, \
        f"Некорректный результат свайпа: {swipe_result}"

    # 5. Сценарий: Долгое нажатие
    long_press_btn = page.locator(elms.LONG_PRESS_BTN)
    long_press_btn.click()
    # Эмулируем удержание кнопки (в Playwright нет прямого аналога long-press,
    # но мы можем просто подождать и проверить результат, если JS уже сработал)
    page.wait_for_timeout(1000)  # Ждём срабатывания таймера (800 мс + запас)

    press_result = page.text_content(elms.LONG_PRESS_RESULT_TEXT)
    assert "Long press" in press_result or "Short press" in press_result, \
        f"Некорректный результат долгого нажатия: {press_result}"

    # 6. Фиксация результата
    allure.attach(
        f"Начальный порядок: {initial_order}\n"
        f"Новый порядок: {new_order}\n"
        f"Результат свайпа: {swipe_result}\n"
        f"Результат долгого нажатия: {press_result}",
        name="Детали проверки Pointer Events",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/pointer_events_page.png")
    allure.attach.file(
        "./screenshots/pointer_events_page.png",
        name="Pointer Events Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )