# tests/ui/test_net_cons_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.net_cons_page import NetworkConsolePageElms

@allure.feature("Network & Console")
@allure.story("Базовая проверка страницы Network & Console")
@allure.title("Тест: Открытие страницы Network & Console и валидация контента")
@allure.description(
    "Проверяет переход на страницу Network & Console с главной страницы, "
    "корректность URL, видимость заголовка, описания и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_net_cons_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Network & Console через меню ---
    with allure.step("2. Переход на страницу Network & Console через меню"):
        user.click_element(MainPageElms.LINK_NETCONS)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = NetworkConsolePageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        fetch_json_btn_locator = page.locator(elms.FETCH_JSON_BTN)
        fetch_error_btn_locator = page.locator(elms.FETCH_ERROR_BTN)
        log_console_btn_locator = page.locator(elms.LOG_CONSOLE_BTN)
        throw_error_btn_locator = page.locator(elms.THROW_ERROR_BTN)
        csp_violation_btn_locator = page.locator(elms.CSP_VIOLATION_BTN)
        event_log_list_locator = page.locator(elms.EVENT_LOG_LIST)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/network_console" in page.url, f"Ожидался URL с '/network_console', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок 'Network & Console' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка наличия кнопок действий ---
    with allure.step("6. Проверка наличия кнопок действий"):
        assert fetch_json_btn_locator.is_visible(), "Кнопка Fetch JSON не видна"
        assert fetch_error_btn_locator.is_visible(), "Кнопка Fetch Error не видна"
        assert log_console_btn_locator.is_visible(), "Кнопка Log to Console не видна"
        assert throw_error_btn_locator.is_visible(), "Кнопка Throw Error не видна"
        assert csp_violation_btn_locator.is_visible(), "Кнопка CSP Violation не видна"

    # --- Шаг 7: Проверка списка логов (ИСПРАВЛЕНО) ---
    with allure.step("7. Проверка наличия списка логов событий"):
        # Используем count() вместо is_present() — проверяем наличие элемента в DOM
        assert event_log_list_locator.count() > 0, "Список логов событий отсутствует в DOM"

        # Проверяем, что список изначально пуст (это ожидаемое состояние)
        items_count = event_log_list_locator.locator("li").count()
        assert items_count == 0, f"Ожидается пустой список логов, но найдено {items_count} записей"

    # --- Шаг 8: Проверка вспомогательных элементов ---
    with allure.step("8. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 9: Фиксация визуального состояния (Скриншот) ---
    with allure.step("9. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"network_console_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Network & Console",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("10. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Кнопки действий: все видны\n"
            f"Список логов: присутствует в DOM (пустой)\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Network & Console",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Network & Console успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"🔘 Кнопки действий: все найдены")
    debug_print(f"📋 Список логов: найден в DOM (пустой, как и ожидается)")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")