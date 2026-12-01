# tests/ui/test_dyna_cont_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.dyna_ctrls_page import DynaCtrlsPageElms

def test_dyna_ctrls_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_DYNACTRLS)
    user.wait_sec(1)

    elms = DynaCtrlsPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    checkbox = page.locator(elms.PAGE_CHECKBOX)
    checked_checkbox = page.locator(elms.CHECKED_CHECKBOX)
    add_button = page.locator(elms.ADD_BUTTON)
    remove_button = page.locator(elms.REMOVE_BUTTON)
    enable_disable = page.locator(elms.ENABLE_DISABLE)
    enable_button = page.locator(elms.ENABLE_BUTTON)
    disable_button = page.locator(elms.DISABLE_BUTTON)
    input_field = page.locator(elms.NOT_ACTIVE_INPUT)

    # проверки
    user.make_screenshot("dyna_ctrls_page_open")
    assert "/dynamic_controls" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert checkbox.count() == 1, "Чекбокс"
    assert remove_button.count() == 1, "Кнопка удалить"
    assert enable_button.count() == 1, "Кнопка активировать"
    assert input_field.count() == 1, "Кнопка активировать"
    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")