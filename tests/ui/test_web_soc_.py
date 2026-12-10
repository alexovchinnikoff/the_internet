# tests/ui/test_web_soc_page_open.py

import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPageElms

@allure.feature("WebSocket")
@allure.story("Навигация на страницу WebSocket и проверка обмена сообщениями")
@allure.title("Тест: Подключение, отправка и получение сообщений через WebSocket")
@allure.description(
    "Проверяет полный сценарий работы с WebSocket на странице:\n"
    "1. Переход на страницу WebSocket.\n"
    "2. Корректность URL и видимость базовых элементов.\n"
    "3. Проверка начального состояния (отключено).\n"
    "4. Установление соединения и активация элементов управления.\n"
    "5. Отправка сообщения и проверка эхо‑ответа от сервера.\n"
    "6. Разрыв соединения и возврат в начальное состояние.\n"
    "7. Фиксацию результатов в отчёте Allure."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_websocket_connection_and_messaging(page: Page):
    """
    Проверяет работу с WebSocket:
    - навигацию с главной страницы;
    - загрузку страницы и видимость элементов;
    - сценарии подключения, отправки сообщения и отключения;
    - фиксацию результатов в отчёте Allure.
    """

    user = User(page)

    # --- Шаг 1: Переход на главную страницу ---
    with allure.step("Переход на главную страницу приложения"):
        user.open_page(MainPage.url)
        user.wait_sec(1)  # Минимальное ожидание для стабилизации страницы

    # --- Шаг 2: Переход на страницу WebSocket ---
    with allure.step("Клик по ссылке для перехода на страницу WebSocket"):
        user.click_element(MainPageElms.LINK_WEBSOC)
        page.wait_for_load_state("networkidle")  # Ждём полной загрузки страницы и скриптов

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
        messages_list_locator = page.locator(elms.MESSAGES_LIST)

    # --- Шаг 4: Валидация URL и базовых элементов ---
    with allure.step("Проверка корректности URL и видимости базовых элементов"):
        # Исправлен URL: страница WebSocket находится по пути /websocket
        assert "/websocket" in page.url, f"Ожидался URL с '/websocket', но получен: {page.url}"

        assert header_locator.is_visible(), "Заголовок страницы не отображается"
        assert description_locator.is_visible(), "Описание страницы не видно"

    # --- Шаг 5: Проверка начального состояния ---
    with allure.step("Проверка начального состояния (Disconnected)"):
        initial_status = connection_status_locator.text_content()
        assert initial_status == "Disconnected", f"Некорректное начальное состояние: {initial_status}"

        assert connect_button_locator.is_enabled(), "Кнопка 'Connect' должна быть активна"
        assert disconnect_button_locator.is_disabled(), "Кнопка 'Disconnect' должна быть неактивна"
        assert message_input_locator.is_disabled(), "Поле ввода сообщений должно быть заблокировано"
        assert send_button_locator.is_disabled(), "Кнопка 'Send' должна быть неактивна"

    # --- Шаг 6: Сценарий: Подключение к WebSocket ---
    with allure.step("Установление WebSocket соединения"):
        connect_button_locator.click()
        page.wait_for_timeout(3000)  # Ждём установления соединения

        connected_status = connection_status_locator.text_content()
        assert connected_status == "Connected", f"Соединение не установлено: {connected_status}"

        # Проверяем, что элементы управления стали доступны
        assert disconnect_button_locator.is_enabled(), "Кнопка 'Disconnect' не стала активной"
        assert message_input_locator.is_enabled(), "Поле ввода сообщений не разблокировано"
        assert send_button_locator.is_enabled(), "Кнопка 'Send' не стала активной"

    # --- Шаг 7: Сценарий: Отправка сообщения и проверка эхо‑ответа ---
    with allure.step("Отправка сообщения и проверка эхо‑ответа"):
        test_message = "Hello WebSocket!"
        message_input_locator.fill(test_message)
        send_button_locator.click()

        page.wait_for_timeout(2000)  # Ждём ответ от сервера

        # Получаем последние сообщения из списка
        sent_message_locator = messages_list_locator.locator(elms.SENT_MESSAGE).last
        received_message_locator = messages_list_locator.locator(elms.RECEIVED_MESSAGE).last

        assert sent_message_locator.is_visible(), "Сообщение 'Sent' не появилось в списке"
        assert received_message_locator.is_visible(), "Эхо‑сообщение 'Received' не появилось"

        sent_text = sent_message_locator.text_content()
        received_text = received_message_locator.text_content()

        assert sent_text == test_message, f"Отправленное сообщение некорректно: {sent_text}"
        assert received_text == f"Echo: {test_message}", f"Эхо‑ответ некорректен: {received_text}"

    # --- Шаг 8: Сценарий: Разрыв соединения ---
    with allure.step("Разрыв WebSocket соединения"):
        disconnect_button_locator.click()
        page.wait_for_timeout(1000)

        final_status = connection_status_locator.text_content()
        assert "Disconnected" in final_status, f"Соединение не разорвано: {final_status}"

    # --- Шаг 9: Проверка возврата в начальное состояние ---
    with allure.step("Проверка возврата в начальное состояние"):
        assert connect_button_locator.is_enabled(), "Кнопка 'Connect' не вернулась в активное состояние"
        assert disconnect_button_locator.is_disabled(), "Кнопка 'Disconnect' осталась активной"
        assert message_input_locator.is_disabled(), "Поле ввода сообщений осталось разблокированным"
        assert send_button_locator.is_disabled(), "Кнопка 'Send' осталась активной"

    # --- Шаг 10: Фиксация результатов в отчёте Allure ---
    with allure.step("Фиксация результатов проверки WebSocket"):
        allure.attach(
            f"Начальное состояние: {initial_status}\n"
            f"Состояние после подключения: {connected_status}\n"
            f"Отправленное сообщение: {test_message}\n"
            f"Эхо‑ответ: {received_text}\n"
            f"Финальное состояние: {final_status}\n"
            f"Все элементы управления корректно переключаются",
            name="Детали проверки WebSocket",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Шаг 11: Создание скриншота и прикрепление к отчёту ---
    with allure.step("Создание скриншота страницы"):
        screenshot_path = "./screenshots/web_soc_page.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="Скриншот страницы WebSocket",
            attachment_type=allure.attachment_type.PNG
        )

    # --- Финальная фиксация успешного прохождения теста ---
    with allure.step("Тест завершён успешно: все проверки пройдены"):
        allure.attach(
            "✓ Страница WebSocket загружена корректно\n"
            "✓ URL соответствует ожидаемому\n"
            "✓ Заголовок и описание видны\n"
            "✓ Начальное состояние (Disconnected) подтверждено\n"
            "✓ Соединение успешно установлено\n"
            "✓ Отправка сообщения и получение эхо‑ответа работают\n"
            "✓ Разрыв соединения и возврат в исходное состояние работают",
            name="Итог проверки WebSocket",
            attachment_type=allure.attachment_type.TEXT
        )

    # --- Отладочные принты (только для локального запуска) ---
    # Примечание: print оставлен для локального запуска, чтобы видеть логи в терминале
    print(f"\n✅ Страница WebSocket успешно загружена")
    print(f"📍 Текущий URL: {page.url}")
    print(f"📄 Заголовок страницы: {header_locator.inner_text()}")
    print(f"📊 Начальное состояние: {initial_status}")
    print(f"📊 Состояние после подключения: {connected_status}")
    print(f"📝 Отправленное сообщение: {test_message}")
    print(f"📝 Эхо‑ответ: {received_text}")
    print(f"📊 Финальное состояние: {final_status}")
    print("⏳ Ожидание завершено, все проверки пройдены")
    print(f"📸 Скриншот сохранён как '{screenshot_path}'")