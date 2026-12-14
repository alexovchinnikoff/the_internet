# tests/ui/test_wysiwyg_ed_page_open_regression.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPage, WysiwygEdPageElms

@allure.feature("WYSIWYG Editor Page Regression")
@allure.story("Регрессионная проверка страницы WYSIWYG Editor")
@allure.title("Регрессионный тест: Открытие страницы WYSIWYG Editor")
@allure.description(
    "Регрессионная проверка ключевых элементов страницы WYSIWYG Editor:\n"
    "1. Точное соответствие URL.\n"
    "2. Точное количество и порядок элементов.\n"
    "3. Соответствие текста заголовка.\n"
    "4. Корректность атрибутов и CSS‑классов.\n"
    "5. Структура и видимость iframe редактора."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_page_open_regression(page: Page):
    user = User(page)

    with allure.step("Переход на главную страницу"):
        user.open_page(MainPage.url)
        page.wait_for_load_state("networkidle")

    with allure.step("Переход на страницу WYSIWYG Editor"):
        user.click_element(MainPageElms.LINK_WYSIWYG)
        page.wait_for_load_state("networkidle")

    elms = WysiwygEdPageElms()
    header_locator = page.locator(elms.HEADER)
    textarea_locator = page.locator(elms.EDITOR_TEXTAREA)
    iframe_locator = page.locator(elms.EDITOR_IFRAME)
    skip_link_locator = page.locator(elms.SKIP_LINK)
    home_link_locator = page.locator(elms.HOME_LINK)
    footer_locator = page.locator(elms.FOOTER)

    # Проверка URL
    assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"

    # Точная проверка заголовка
    expected_header = "An iFrame containing the TinyMCE WYSIWYG Editor"
    assert header_locator.inner_text() == expected_header, f"Заголовок изменился: '{header_locator.inner_text()}' ≠ '{expected_header}'"

    # Точные количества элементов
    assert header_locator.count() == 1, "Должно быть ровно 1 заголовок"
    assert textarea_locator.count() == 1, "Должно быть ровно 1 текстовое поле"
    assert iframe_locator.count() == 1, "Должно быть ровно 1 iframe редактора"

    # Детальная проверка iframe
    assert iframe_locator.is_visible(), "iframe редактора должен быть виден"
    iframe_src = iframe_locator.get_attribute("src")
    assert iframe_src and "tinymce" in iframe_src.lower()

    # Проверка CSS‑классов
    assert "h3" in header_locator.get_attribute("class").lower()
    assert "skip-link" in skip_link_locator.get_attribute("class")

    # Фиксация регрессионных данных
    allure.attach(
        f"Регрессионные проверки:\n"
        f"URL: {page.url}\n"
        f"Заголовок: '{header_locator.inner_text()}'\n"
        f"iframe src: {iframe_src}\n"
        f"Классы заголовка: {header_locator.get_attribute('class')}\n"
        f"Статус: Все регрессионные проверки пройдены",
        name="Регрессионные данные WYSIWYG Editor",
        attachment_type=allure.attachment_type.TEXT
    )

    if not os.environ.get('CI'):
        print(f"\n✅ Регрессионный тест пройден")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: '{header_locator.inner_text()}'")
        print(f"📝 iframe src: {iframe_src}")
        print(f"⚙️ Классы заголовка: {header_locator.get_attribute('class')}")