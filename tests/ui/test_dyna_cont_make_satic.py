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

    user.click_element(DynaContPageElms.MAKE_STATIC)
    text_up_before = page.locator("//div[@class='large-10 columns']").nth(0).inner_text()
    text_mid_before = page.locator("//div[@class='large-10 columns']").nth(1).inner_text()
    text_low_before = page.locator("//div[@class='large-10 columns']").nth(2).inner_text()

    user.click_element(DynaContPageElms.MAKE_STATIC)
    text_up_after = page.locator("//div[@class='large-10 columns']").nth(0).inner_text()
    text_mid_after = page.locator("//div[@class='large-10 columns']").nth(1).inner_text()
    text_low_after = page.locator("//div[@class='large-10 columns']").nth(2).inner_text()

    # проверки
    user.make_screenshot("dyna_cont_page_open")
    assert "/dynamic_content" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert text_up_before == text_up_after
    assert text_mid_before == text_mid_after
    assert text_low_before != text_low_after

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")