# tests/ui/test_dropdown__page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dropdown_page import DropDownPageElms

def test_dropdown_page_open(page: Page):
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
    values_selected = page.locator(elms.VALUES_SELECTED)

    # проверки
    user.make_screenshot("dropdown_page_open")
    assert "/dropdown" in page.url or "/custom_dropdown"in page.url , "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"

    assert droplist.is_visible(), "Выпадающий список виден"
    assert values.count() == 5, "Количество объектов корректное"
    assert values_selected.count() == 0, "Количество объектов корректное"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print(f"📄 Видны {droplist.count()} ")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dropdown_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")