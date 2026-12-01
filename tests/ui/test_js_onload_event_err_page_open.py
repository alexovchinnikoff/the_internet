# tests/ui/test_js_onload_event_err_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.js_onload_event_err_page import JsOnloadEventErrPageElms

def test_js_onload_event_err_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_EXITINT)
    user.wait_sec(1)

    elms = JsOnloadEventErrPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    example_1 = page.locator(elms.EXAMPLE_1)
    example_2 = page.locator(elms.EXAMPLE_2)

    # проверки
    user.make_screenshot("dyna_load_page_open")
    assert "/dynamic_loading" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert example_1.count() == 1, "Чекбокс"
    assert example_2.count() == 1, "Кнопка удалить"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")