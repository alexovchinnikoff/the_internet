# tests/ui/test_jquery_ui_menus_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.jquery_ui_menus_page import JqueryUiMenusPageElms, JqueryUiMenusPage

@allure.feature("jQuery UI Menu")
@allure.story("Базовая проверка страницы jQuery UI Menu")
@allure.title("Тест: Открытие страницы jQuery UI Menu и валидация контента")
@allure.description(
    "Проверяет переход на страницу jQuery UI Menu через меню, корректность URL, "
    "видимость заголовка и вспомогательных элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_jquery_ui_menu_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу jQuery UI Menu через меню ---
    with allure.step("2. Переход на страницу jQuery UI Menu через меню"):
        user.click_element(MainPageElms.LINK_JQUERYUIMENUS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = JqueryUiMenusPageElms()

        header_locator = page.locator(elms.HEADER)
        menu_root_locator = page.locator(elms.MENU_ROOT)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/jqueryui/menu" in page.url, f"Ожидался URL с '/jqueryui/menu', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка ---
    with allure.step("5. Проверка видимости заголовка страницы"):
        header_locator.wait_for(state="visible", timeout=5000)
        assert header_locator.is_visible(), "Заголовок 'JQueryUI - Menu' не виден"
        header_text = header_locator.inner_text()

    # --- Шаг 6: Проверка корневого меню ---
    with allure.step("6. Проверка видимости корневого меню"):
        menu_root_locator.wait_for(state="visible", timeout=5000)
        assert menu_root_locator.is_visible(), "Корневое меню не видно"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.count() == 1, "Домашняя ссылка не найдена"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"jquery_ui_menu_basic.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот базовой проверки jQuery UI Menu",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Шаг 9: Финальный отчёт в Allure ---
    with allure.step("9. Формирование итогового отчёта"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_text}\n"
            f"Корневое меню: ✅\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог базовой проверки jQuery UI Menu",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Базовая проверка страницы jQuery UI Menu пройдена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_text}")
    debug_print(f"👀 Корневое меню: видно")
    debug_print(f"📸 Скриншот: {screenshot_path}")