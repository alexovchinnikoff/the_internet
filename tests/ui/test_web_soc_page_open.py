# tests/ui/test_web_soc_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPage, WebSocPageElms


@allure.feature("WebSocket — Базовый сценарий")
@allure.story("Навигация на страницу WebSocket и проверка базового контента")
@allure.title("Тест: Открытие страницы WebSocket и валидация базового состояния")
@allure.description(
    "Проверяет базовый сценарий работы со страницей WebSocket:\n"
    "1. Переход на страницу WebSocket с главной страницы.\n"
    "2. Корректность URL страницы.\n"
    "3. Видимость заголовка и описания страницы.\n"
    "4. Проверка начального состояния элементов управления (статус 'Disconnected', кнопки неактивны).\n"
    "5. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_websoc_page_open(page: Page,screenshot_dir, debug_print):
    """
    Проверяет открытие страницы WebSocket:
    - навигацию с главной страницы;
    - загрузку страницы и видимость ключевых элементов;
    - начальное состояние интерфейса (Disconnected);
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1) # Стабилизация страницы без лишних задержек

    # --- Шаг 2: Переход на страницу WebSocket ---
    with allure.step("Клик по ссылке для перехода на страницу WebSocket"):
        user.click_element(MainPageElms.LINK_WEBSOC)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов элементов страницы ---
    with allure.step("Локализация ключевых элементов страницы WebSocket"):
        elms = WebSocPageElms()

        header_locator = page.locator(elms.HEADER)
        description_locator = page.locator(elms.DESCRIPTION)
        connection_status_locator = page.locator(elms.CONNECTION_STATUS)
        connect_button_locator = page.locator(elms.CONNECT_BUTTON)
        disconnect_button_locator = page.locator(elms.DISCONNECT_BUTTON)
        message_input_locator = page.locator(elms.MESSAGE_INPUT)
        send_button_locator = page.locator(elms.SEND_BUTTON)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        # Исправлен URL: страница WebSocket находится по пути /websocket
        assert "/websocket" in page.url, f"Ожидался URL с '/websocket', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Проверка начального состояния (Disconnected) ---
    with allure.step("Проверка начального состояния интерфейса (Disconnected)"):
        initial_status = connection_status_locator.text_content()
        assert initial_status == "Disconnected", f"Некорректное начальное состояние: {initial_status}"

        # Проверяем, что элементы управления находятся в ожидаемом начальном состоянии
        assert connect_button_locator.is_enabled(), "Кнопка 'Connect' должна быть активна"
        assert disconnect_button_locator.is_disabled(), "Кнопка 'Disconnect' должна быть неактивна"
        assert message_input_locator.is_disabled(), "Поле ввода сообщений должно быть заблокировано"
        assert send_button_locator.is_disabled(), "Кнопка 'Send' должна быть неактивна"

    # --- Шаг 6: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки базового состояния"):
        allure.attach(
            f"URL страницы: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Описание: {description_locator.inner_text()}\n"
            f"Статус соединения: {initial_status}\n"
            f"Состояние кнопок:\n"
            f"  - Connect: {'Активна' if connect_button_locator.is_enabled() else 'Неактивна'}\n"
            f"  - Disconnect: {'Активна' if disconnect_button_locator.is_enabled() else 'Неактивна'}\n"
            f"  - Send: {'Активна' if send_button_locator.is_enabled() else 'Неактивна'}\n"
            f"  - Поле ввода: {'Активно' if message_input_locator.is_enabled() else 'Заблокировано'}",
            name="Детали проверки базового состояния WebSocket",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 7: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_dir = PROJECT_ROOT / "reports" / "prtscr"
        screenshot_dir.mkdir(parents=True, exist_ok=True)

        filename = "web_soc_page_open.png"
        screenshot_path = screenshot_dir / filename

        page.screenshot(path=str(screenshot_path))

        allure.attach.file(
            str(screenshot_path),
            name=f"WebSocket Page Open Screenshot ({filename})",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все базовые проверки пройдены"):
        allure.attach(
            "✓ Страница WebSocket загружена корректно\n"
            "✓ URL соответствует ожидаемому (/websocket)\n"
            "✓ Заголовок и описание страницы видны\n"
            "✓ Статус соединения: Disconnected\n"
            "✓ Элементы управления находятся в корректном начальном состоянии",
            name="Итог проверки базового состояния WebSocket",
            attachment_type=allure.attachment_type.TEXT
        )
    # --- Отладочные принты (только для локального запуска) ---
    debug_print(f"\n✅ Страница WebSocket успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {description_locator.inner_text()}")
    debug_print(f"🔌 Статус соединения: {initial_status}")
    debug_print("⏳ Базовые проверки завершены успешно")
    debug_print(f"📸 Скриншот сохранён как '{screenshot_path}'")