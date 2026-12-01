# tests/ui/test_form_vaid_page_open.py
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.form_valid_page import FormValPageElms

def test_form_vaid_page_open(page: Page):
    # Инициализируем класс
    user = User(page)
    # Действия
    user.open_page(MainPage.url)
    user.wait_sec(1)

    user.click_element(MainPageElms.LINK_FORMVALID)
    user.wait_sec(1)

    elms = FormValPageElms()

    # локаторы к переменные
    page_header = page.locator(elms.PAGE_HEADER)
    page_text = page.locator(elms.PAGE_TEXT)
    page_name = page.locator(elms.FIELD_NAME)
    page_email = page.locator(elms.FIELD_EMAIL)
    page_age = page.locator(elms.FIELD_AGE)
    page_site = page.locator(elms.FIELD_SITE)
    page_pass = page.locator(elms.FIELD_PASS)
    page_checkbox = page.locator(elms.CHECKBOX)
    page_button = page.locator(elms.BUTTON)

    # проверки
    user.make_screenshot("form_valid_page_open")
    assert "/form_validation" in page.url, "Урл корректный"
    assert page_header.is_visible(), "Заголовок виден"
    assert page_text.is_visible(), "Текст виден"
    assert page_name.count() == 1, "Поле Имя"
    assert page_email.count() == 1, "Поле Почта"
    assert page_age.count() == 1, "Поле Возраст"
    assert page_site.count() == 1, "Поле Сайт"
    assert page_pass.count() == 1, "Поле Пароль"
    assert page_checkbox.count() == 1, "Поле Чекбокс"
    assert page_button.count() == 1, "Поле Кнопка"

    # Вывод результатов в консоль
    print(f"\n✅ Страница успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Виден заголовок страницы: {page_header.inner_text()}")
    print("⏳ Ожидание 1,5 секунд...")

    # Скриншот
    page.screenshot(path="D:/Projects/the_internet/prtscr/open_dyna_cont_page_screenshot.png")
    print("📸 Скриншот сохранен как 'open_dropdown_page_screenshot.png'")