# tests/ui/test_drag_drop_move_a.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.drag_drop_page import DragNDropPageElms

def test_drag_drop_move_a(page: Page):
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

    text_before_a = obj_a.inner_text().strip()
    text_before_b = obj_b.inner_text().strip()

    print(f"📝 ДО: A='{text_before_a}', B='{text_before_b}'")

    # Проверка начальных значений (чтобы тест не прошел, если страница не загрузилась)
    assert text_before_a in ["A", "B"], "В квадрате A нет ожидаемой буквы"
    assert text_before_b in ["A", "B"], "В квадрате B нет ожидаемой буквы"
    assert text_before_a != text_before_b, "Надписи в квадратах одинаковые до начала теста!"

    # Выполняем перетаскивание (A -> B)
    obj_a.drag_to(obj_b)
    user.wait_sec(1)

    # Получаем текст ПОСЛЕ перетаскивания
    text_after_a = obj_a.inner_text().strip()
    text_after_b = obj_b.inner_text().strip()

    # проверки
    user.make_screenshot("drag_drop_page_open")
    assert "/drag_and_drop" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert objs.count() == 2, "Количество объектов корректное"
    assert text_after_a == text_before_b, f"Надпись в A не обновилась. Ожидалось '{text_before_b}', но получили '{text_after_a}'"
    assert text_after_b == text_before_a, f"Надпись в B не обновилась. Ожидалось '{text_before_a}', но получили '{text_after_b}'"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print(f"📄 Видны {objs.count()} два объекта - квадрата")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_drag_drop_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_drag_drop_page_screenshot.png'")