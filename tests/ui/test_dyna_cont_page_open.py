# tests/ui/test_dyna_cont_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_cont_page import DynaContPageElms

def test_dyna_cont_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_DYNACONT)
    user.wait_sec(1)

    elms = DynaContPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    page_images = page.locator(elms.PAGE_IMAGES)
    text = page.locator(elms.TEXT)
    make_static = page.locator(elms.MAKE_STATIC)
    # проверки
    user.make_screenshot("dyna_cont_page_open")
    assert "/dynamic_content" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert page_images.count() == 3, "3 картинки"
    assert text.count() == 3, "3 подписи картинок"
    assert make_static.is_visible(), "ссылка видна"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")