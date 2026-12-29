# tests/ui/test_inf_scroll_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.inf_scroll_page import InfScrollPageElms, InfScrollPage

@allure.feature("Infinite Scroll")
@allure.story("Базовая проверка страницы Infinite Scroll")
@allure.title("Тест: Открытие страницы Infinite Scroll и валидация структуры")
@allure.description(
    "Проверяет переход на страницу, корректность URL и видимость ключевых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_inf_scroll_page_open(page: Page, screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Infinite Scroll ---
    with allure.step("2. Переход на страницу Infinite Scroll через меню"):
        user.click_element(MainPageElms.LINK_INFSCROLL)
        page.wait_for_load_state("networkidle")

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация элементов"):
        elms = InfScrollPageElms()

        header_locator = page.locator(elms.HEADER)
        example_locator = page.locator(elms.EXAMPLE_CONTAINER)
        scroll_container_locator = example_locator.locator(".scroll")
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/infinite_scroll" in page.url, f"Ожидался URL с '/infinite_scroll', но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка ---
    with allure.step("5. Проверка заголовка"):
        assert header_locator.is_visible(), "Заголовок 'Infinite Scroll' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка контейнера прокрутки ---
    with allure.step("6. Проверка контейнера прокрутки"):
        assert example_locator.is_visible(), "Основной контейнер не виден"
        assert scroll_container_locator.is_visible(), "Контейнер прокрутки не виден"
        debug_print("✅ Контейнер прокрутки найден и видим.")

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов"):
        assert skip_link_locator.is_visible(), "Skip link не виден"
        assert home_link_locator.is_visible(), "Home link не виден"

    # --- Шаг 8: Скриншот ---
    with allure.step("8. Создание скриншота"):
        screenshot_path = screenshot_dir / "inf_scroll_page.png"
        page.screenshot(path=str(screenshot_path))
        allure.attach.file(
            str(screenshot_path),
            name="Infinite Scroll Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Отчёт ---
    with allure.step("9. Формирование отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Контейнер прокрутки: ✅\n"
            f"Вспомогательные элементы: ✅\n"
            f"Скриншот: {screenshot_path}",
            name="Итог проверки Infinite Scroll",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты ---
    debug_print("✅ Страница Infinite Scroll успешно загружена и проверена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все базовые проверки пройдены")