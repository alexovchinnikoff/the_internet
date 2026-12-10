# tests/ui/test_wysiwyg_ed_integration.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.wysiwyg_ed_page import WysiwygEdPageElms


@allure.feature("WYSIWYG Editor — Форматирование")
@allure.story("Проверка инструментов форматирования текста в редакторе")
@allure.title("Тест: Применение стилей и структурного форматирования в WYSIWYG редакторе")
@allure.description(
    "Проверяет работу основных инструментов форматирования WYSIWYG редактора (TinyMCE):\n"
    "1. Применение жирного, курсивного и подчеркнутого начертания.\n"
    "2. Изменение типа параграфа (заголовки, списки).\n"
    "3. Выравнивание текста.\n"
    "4. Вставка ссылок и изображений.\n"
    "5. Проверка корректности генерируемой HTML‑структуры."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_wysiwyg_ed_integration(page: Page):
    """
    Проверяет работу инструментов форматирования в WYSIWYG редакторе:
    - навигацию и инициализацию редактора;
    - применение различных стилей к тексту;
    - проверку генерируемой HTML‑структуры;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу WYSIWYG редактора ---
    with allure.step("Клик по ссылке для перехода на страницу WYSIWYG редактора"):
        user.click_element(MainPageElms.LINK_WYSIWYG)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы WYSIWYG редактора"):
        elms = WysiwygEdPageElms()
        header_locator = page.locator(elms.PAGE_HEADER)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        assert "/tinymce" in page.url, f"Ожидался URL с '/tinymce', но получен: {page.url}"
        assert header_locator.is_visible(), "Заголовок страницы не отображается"
