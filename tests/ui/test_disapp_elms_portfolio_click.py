# tests/ui/test_disapp_elms_portfolio_click.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms

def test_disapp_elms_portfolio_click(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_DISAPPELMS)
    user.wait_sec(1)

    elms = DisAppElmsPageElms()

    user.click_element(elms.HREF_PORTFOLIO)
    user.wait_sec(1)

    # проверки
    user.make_screenshot("disapp_elms_portfolio_click")
    assert "/portfolio" in page.url, "Урл корректный"


    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/disapp_elms_portfolio_click_screenshot.png")
    print("📸 Скриншот сохранен как 'disapp_elms_portfolio_click_screenshot.png'")