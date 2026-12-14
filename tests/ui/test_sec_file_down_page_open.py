# tests/ui/test_sec_file_down_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.sec_file_down_page import SecFileDownPageElms

def test_sec_file_down_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_SECFILE)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = SecFileDownPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    example_1 = page.locator(elms.EXAMPLE_1)
    example_2 = page.locator(elms.EXAMPLE_2)

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # проверки
    user.make_screenshot("dyna_load_page_open")
    assert "/dynamic_loading" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert example_1.count() == 1, "Чекбокс"
    assert example_2.count() == 1, "Кнопка удалить"

    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")