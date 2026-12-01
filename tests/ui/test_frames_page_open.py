# tests/ui/test_frames_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.frames_page import FramesPageElms

def test_frames_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_FRAMES)
    user.wait_sec(1)

    elms = FramesPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_hrefs= page.locator(elms.HREFS)

    # проверки
    user.make_screenshot("frames_page_open")
    assert "/frames" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_hrefs.count() == 2, "Количество ссылок корректное"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")