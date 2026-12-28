# tests/ui/test_notif_messages_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.notif_messages_page import NotifMessagesPageElms

@allure.feature("Notification Message")
@allure.story("Базовая проверка страницы с уведомлениями")
@allure.title("Тест: Открытие страницы Notification Message и валидация контента")
@allure.description(
    "Проверяет переход на страницу Notification Message с главной страницы, "
    "корректность URL, видимость заголовка, описания и базовых элементов."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_notif_messages_page_open(page: Page,screenshot_dir, debug_print):
    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("1. Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    # --- Шаг 2: Переход на страницу Notification Message через меню ---
    with allure.step("2. Переход на страницу Notification Message через меню"):
        # ИСПРАВЛЕНО: используйте правильное имя локатора из MainPageElms
        user.click_element(MainPageElms.LINK_NOTIFMESSAGES)
        page.wait_for_load_state("networkidle"), "Страница загружается дольше 30 секунд"

    # --- Шаг 3: Инициализация локаторов ---
    with allure.step("3. Локализация ключевых элементов страницы"):
        elms = NotifMessagesPageElms()

        header_locator = page.locator(elms.HEADER)
        desc_locator = page.locator(elms.DESCRIPTION)
        reload_link_locator = page.locator(elms.RELOAD_MSG_LINK)
        notification_msg_locator = page.locator(elms.NOTIFICATION_MSG)
        close_btn_locator = page.locator(elms.NOTIFICATION_CLOSE_BTN)
        skip_link_locator = page.locator(elms.SKIP_LINK)
        home_link_locator = page.locator(elms.HOME_LINK)
        footer_locator = page.locator(elms.FOOTER)

    # --- Шаг 4: Валидация URL ---
    with allure.step("4. Проверка корректности URL"):
        assert "/notification_message" in page.url, f"Ожидался URL с '/notification_message', но получен: {page.url}"

    # --- Шаг 5: Проверка видимости заголовка и описания ---
    with allure.step("5. Проверка видимости заголовка и описания"):
        assert header_locator.is_visible(), "Заголовок 'Notification Message' не виден"
        assert desc_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 6: Проверка наличия элементов уведомлений ---
    with allure.step("6. Проверка наличия элементов уведомления"):
        # Проверка ссылки для перезагрузки
        assert reload_link_locator.is_visible(), "Ссылка перезагрузки сообщения не видна"

        # Проверка уведомления (flash-сообщения)
        assert notification_msg_locator.is_visible(), "Уведомление не отображается"
        msg_text = notification_msg_locator.text_content()
        assert "Action successful" in msg_text, f"Некорректный текст уведомления: {msg_text}"

        # Проверка кнопки закрытия
        assert close_btn_locator.is_visible(), "Кнопка закрытия уведомления не видна"

    # --- Шаг 7: Проверка вспомогательных элементов ---
    with allure.step("7. Проверка вспомогательных элементов страницы"):
        assert skip_link_locator.is_visible(), "Ссылка 'Skip to content' не видна"
        assert home_link_locator.is_visible(), "Домашняя ссылка не видна"
        assert footer_locator.is_visible(), "Подвал страницы не виден"

    # --- Шаг 8: Фиксация визуального состояния (Скриншот) ---
    with allure.step("8. Создание скриншота страницы"):
        screenshot_path = screenshot_dir /"notif_messages_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы Notification Message",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальный отчёт ---
    with allure.step("9. Тест завершён успешно"):
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {header_locator.inner_text()}\n"
            f"Текст уведомления: {msg_text}\n"
            f"Ссылка перезагрузки: видна\n"
            f"Кнопка закрытия: видна\n"
            f"Вспомогательные элементы: проверены\n"
            f"Скриншот сохранён: {screenshot_path}",
            name="Итог проверки Notification Message",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    debug_print("✅ Страница Notification Message успешно загружена")
    debug_print(f"📍 URL: {page.url}")
    debug_print(f"📄 Заголовок: {header_locator.inner_text()}")
    debug_print(f"📝 Описание: {desc_locator.inner_text()}")
    debug_print(f"📢 Текст уведомления: {msg_text}")
    debug_print(f"↻ Ссылка перезагрузки: найдена")
    debug_print(f"✕ Кнопка закрытия: найдена")
    debug_print(f"⚙️ Вспомогательные элементы: все найдены")
    debug_print(f"📸 Скриншот: {screenshot_path}")
    debug_print("✅ Все проверки пройдены")