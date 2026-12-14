# tests/ui/test_live_updates_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.live_updates_page import LiveUpdatesPageElms

@allure.feature("Live Updates")
@allure.story("Базовая проверка страницы серверных событий")
@allure.title("Тест: Открытие страницы Live Updates и валидация контента")
@allure.description(
    "Проверяет переход на страницу с серверными событиями, корректность URL, "
    "видимость заголовка, описания и ключевых элементов управления."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_live_updates_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Live Updates через меню ---
    with allure.step("2. Переход на страницу Live Updates через меню"):
        user.click_element(MainPageElms.LINK_LIVEUPDATE)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = LiveUpdatesPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        start_btn_locator = page.locator(elms.START_BUTTON)
        connection_status_locator = page.locator(elms.CONNECTION_STATUS)
        updates_list_locator = page.locator(elms.UPDATES_LIST)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.PAGE_FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/live_updates" in page.url, f"Ожидался URL с '/live_updates', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        header_locator.wait_for(state="visible", timeout=10000)
        assert header_locator.is_visible(), "Заголовок 'Live Updates' не виден"

        desc_locator.wait_for(state="visible", timeout=5000)
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка начального состояния соединения ---
    with allure.step("6. Проверка начального состояния соединения"):
        connection_status_locator.wait_for(state="visible", timeout=3000)
        assert connection_status_locator.is_visible(), "Статус соединения не отображается"

        not_connected_status = page.locator(elms.NOT_CONNECTED_STATUS)
        assert not_connected_status.is_visible(), "Статус 'Not connected' не отображается"

    # --- Шаг 7: Проверка кнопки запуска ---
    with allure.step("7. Проверка состояния кнопки запуска"):
        start_btn_locator.wait_for(state="visible", timeout=3000)
        assert start_btn_locator.is_visible(), "Кнопка 'Start' не видна"
        assert not start_btn_locator.is_disabled(), "Кнопка 'Start' должна быть активна"

    # --- Шаг 8: Проверка контейнера для обновлений ---
    with allure.step("8. Проверка контейнера для обновлений"):
        assert updates_list_locator.count() > 0, "Контейнер для обновлений отсутствует в DOM"

    # --- Шаг 9: Проверка вспомогательных элементов ---
    with allure.step("9. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 10: Фиксация визуального состояния (Скриншот) ---
    with allure.step("10. Создание скриншота страницы"):
        screenshot_path = "./screenshots/live_updates_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Live Updates",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("11. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {desc_locator.inner_text()}\n"
            f"Статус соединения: 'Not connected'\n"
            f"Кнопка 'Start': активна\n"
            f"Контейнер обновлений: виден\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Live Updates",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Live Updates успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"🔌 Статус соединения: 'Not connected'")
    debug_print(f"▶️ Кнопка 'Start': активна")
    debug_print(f"📋 Контейнер обновлений: виден")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")