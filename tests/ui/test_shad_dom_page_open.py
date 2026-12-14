# tests/ui/test_shad_dom_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.shad_dom_page import ShadDomPageElms

@allure.feature("Simple Template with Web Components")
@allure.story("Базовая проверка страницы с Web Components")
@allure.title("Тест: Открытие страницы Simple Template и валидация контента")
@allure.description(
    "Проверяет переход на страницу Simple Template с главной страницы, "
    "корректность URL, видимость заголовка, вспомогательных элементов и базовых структур."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_shad_dom_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Simple Template через меню ---
    with allure.step("2. Переход на страницу Simple Template через меню"):
        user.click_element(MainPageElms.LINK_SHADDOM)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = ShadDomPageElms()

        header_locator = page.locator(elms.HEADER)
        custom_element_locator = page.locator(elms.CUSTOM_ELEMENT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/shadowdom" in page.url, f"Ожидался URL с '/shadowdom', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка"):
        page.wait_for_selector(elms.HEADER, state="visible")
        assert header_locator.is_visible(), "Заголовок 'Simple template' не виден"

    # --- Шаг 6: Проверка наличия кастомных элементов ---
    with allure.step("6. Проверка наличия кастомных элементов"):
        custom_elements_count = custom_element_locator.count()
        assert custom_elements_count >= 1, f"Кастомные элементы не найдены. Найдено: {custom_elements_count}"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = "./screenshots/simple_template_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Simple Template",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Кастомных элементов: {custom_elements_count}\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Simple Template",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Simple Template успешно загружена")
        print(f"📍 URL: {page.url}")
        print(f"📄 Заголовок: {header_locator.inner_text()}")
        print(f"⚙️ Кастомных элементов: {custom_elements_count}")
        print(f"⚙️ Вспомогательные элементы: все найдены")
        print(f"📸 Скриншот: {screenshot_path}")
        print("✅ Все проверки пройдены")
        print("="*50 + "\n")