# tests/ui/test_drag_drop_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.drag_drop_page import DragNDropPageElms

def test_drag_drop_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_DRAGNDROP)
    user.wait_sec(1)

    elms = DragNDropPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)

    obj_a = page.locator(elms.OBJECT_LEFT)
    obj_b = page.locator(elms.OBJECT_RIGHT)
    objs = page.locator(elms.OBJECTS)

    # проверки
    user.make_screenshot("drag_drop_page_open")
    assert "/drag_and_drop" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"

    assert obj_a.is_visible(), "Объект слева виден"
    assert obj_b.is_visible(), "Объект справа виден"
    assert objs.count() == 2, "Количество объектов корректное"


    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print(f"📄 Видны {objs.count()} два объекта - квадрата")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_drag_drop_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_drag_drop_page_screenshot.png'")