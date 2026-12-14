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
    "Проверяет переход на страницу, видимость заголовка, контейнера прокрутки "
    "и наличие рабочей ссылки 'next page'."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_inf_scroll_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Infinite Scroll ---
    with allure.step("2. Переход на страницу Infinite Scroll через меню"):
        user.click_element(MainPageElms.LINK_INFSCROLL)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация элементов"):
        elms = InfScrollPageElms()

        header_locator = page.locator(elms.HEADER)
        scroll_container_locator = page.locator(elms.SCROLL_CONTAINER)
        next_page_link_locator = page.locator(elms.NEXT_PAGE_LINK)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/infinite_scroll" in page.url, f"Ожидался URL с '/infinite_scroll', но получен: {page.url}"

    # --- Шаг 5: Проверка заголовка ---
    with allure.step("5. Проверка заголовка"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'Infinite Scroll' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка контейнера прокрутки ---

    with allure.step("6. Проверка контейнера прокрутки"):
        example_locator = page.locator("div.example")
        example_locator.wait_for(state="visible", timeout=5000)
        assert example_locator.is_visible(), "Основной контейнер (.example) не виден"

        # Ищем контейнер прокрутки внутри .example
        scroll_container_locator = example_locator.locator(".scroll")
        scroll_container_locator.wait_for(state="visible", timeout=3000)
        assert scroll_container_locator.is_visible(), "Контейнер прокрутки (.scroll) не виден"
        print("✅ Контейнер прокрутки найден и видим.")

    # --- Шаг 7: Проверка ссылки 'next page' ---

    with allure.step("7. Проверка ссылки 'next page'"):
        # Ждём контейнер прокрутки
        scroll_container_locator = page.locator("div.example div.scroll")
        scroll_container_locator.wait_for(state="visible", timeout=5000)
        assert scroll_container_locator.is_visible(), "Контейнер .scroll не виден"

        # Ищем ссылку внутри контейнера
        next_page_link_locator = scroll_container_locator.locator("a[href*='/infinite_scroll/1']")

        # Ждём появления ссылки в DOM и её видимости
        next_page_link_locator.wait_for(state="visible", timeout=10000)
        assert next_page_link_locator.is_visible(), "Ссылка 'next page' не видна"

        # Проверяем атрибуты
        href = next_page_link_locator.get_attribute("href")
        assert href is not None, "У ссылки отсутствует атрибут href"
        assert "/infinite_scroll/1" in href, f"Неверный href: {href}"

        print(f"✅ Ссылка 'next page' найдена: {href}")


    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов"):
        assert skip_link_locator.is_visible(), "Skip link не виден"
        assert home_link_locator.is_visible(), "Home link не виден"

    # --- Шаг 9: Скриншот ---
    with allure.step("9. Создание скриншота"):
        screenshot_path = "./screenshots/inf_scroll_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(screenshot_path, name="Infinite Scroll Screenshot",
                           attachment_type=allure.attachment_type.PNG)

    # --- Шаг 10: Отчет ---
    with allure.step("10. Формирование отчета"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Контейнер прокрутки: ✅ (виден)\n"
            f"Ссылка next page: ✅ (видна, href={href})\n"
            f"Структура: ✅ (ссылка внутри контейнера)\n"
            f"Вспомогательные элементы: ✅\n"
            f"Скриншот: {screenshot_path}",
            name="Итог проверки Infinite Scroll",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Тест Infinite Scroll пройден успешно")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"👀 Контейнер прокрутки: виден")
    debug_print(f"🔗 Ссылка next page: активна ({href})")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("=" * 60 + "\n")