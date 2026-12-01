# tests/ui/test_dropdown_opt1_click.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dropdown_page import DropDownPageElms

def test_dropdown_opt4_click(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_DROPDOWN)
    user.wait_sec(1)

    elms = DropDownPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    droplist = page.locator(elms.DROPLIST)
    values = page.locator(elms.VALUES)
    value_4_selected = page.locator(elms.VALUE_4_SELECTED)
    value_4_on_stock = page.locator(elms.VALUE_4_ONSTOCK)

    user.click_element(elms.DROPLIST)
    user.wait_sec(1)

    user.click_element(elms.VALUE_4)
    user.wait_sec(1)

    # скриншот
    user.make_screenshot("dropdown_page_open")
    # Проверки
    assert "/dropdown" in page.url or "/custom_dropdown" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"

    assert droplist.is_visible(), "Выпадающий список виден"
    assert values.count() == 5, f"В выпадающем списке {values.count()} позиций"

    if value_4_on_stock.is_visible():
        user.click_element(elms.VALUE_4)
        user.wait_sec(1)
        assert value_4_selected.count() == 1, "Выбран нужный объект"
    else:
        print(f"📍 Товара нет на складе")

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print(f"📄 Видны {droplist.count()} ")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dropdown_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")