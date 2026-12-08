# tests/ui/test_web_soc_page_open.py
import allure
from playwright.sync_api import Page
from pages.web_soc_page import WebSocPageElms

@allure.feature("WebSocket")
@allure.story("Проверка работы WebSocket‑соединения и обмена сообщениями")
@allure.title("Тест: Подключение, отправка и получение сообщений через WebSocket")
def test_websocket_connection_and_messaging(page: Page):
    elms = WebSocPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/websocket")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка начального состояния
    initial_status = page.text_content(elms.CONNECTION_STATUS)
    assert initial_status == "Disconnected", f"Некорректное начальное состояние: {initial_status}"
    assert page.locator(elms.CONNECT_BUTTON).is_enabled(), "Кнопка 'Connect' должна быть активна"
    assert page.locator(elms.DISCONNECT_BUTTON).is_disabled(), "Кнопка 'Disconnect' должна быть неактивна"
    assert page.locator(elms.MESSAGE_INPUT).is_disabled(), "Поле ввода сообщений должно быть заблокировано"
    assert page.locator(elms.SEND_BUTTON).is_disabled(), "Кнопка 'Send' должна быть неактивна"

    # 4. Сценарий: Подключение к WebSocket
    page.click(elms.CONNECT_BUTTON)
    page.wait_for_timeout(3000)  # Ждём установления соединения

    connected_status = page.text_content(elms.CONNECTION_STATUS)
    assert connected_status == "Connected", f"Соединение не установлено: {connected_status}"

    # Проверяем, что элементы управления стали доступны
    assert page.locator(elms.DISCONNECT_BUTTON).is_enabled(), "Кнопка 'Disconnect' не стала активной"
    assert page.locator(elms.MESSAGE_INPUT).is_enabled(), "Поле ввода сообщений не разблокировано"
    assert page.locator(elms.SEND_BUTTON).is_enabled(), "Кнопка 'Send' не стала активной"

    # 5. Сценарий: Отправка сообщения и проверка эхо‑ответа
    test_message = "Hello WebSocket!"
    page.fill(elms.MESSAGE_INPUT, test_message)
    page.click(elms.SEND_BUTTON)

    page.wait_for_timeout(2000)  # Ждём ответ от сервера

    sent_message = page.locator(elms.MESSAGES_LIST).locator(elms.SENT_MESSAGE).last
    received_message = page.locator(elms.MESSAGES_LIST).locator(elms.RECEIVED_MESSAGE).last

    assert sent_message.is_visible(), "Сообщение 'Sent' не появилось в списке"
    assert received_message.is_visible(), "Эхо‑сообщение 'Received' не появилось"

    assert sent_message.text_content() == test_message, f"Отправленное сообщение некорректно: {sent_message.text_content()}"
    assert received_message.text_content() == f"Echo: {test_message}", f"Эхо‑ответ некорректен: {received_message.text_content()}"

    # 6. Сценарий: Разрыв соединения
    page.click(elms.DISCONNECT_BUTTON)
    page.wait_for_timeout(1000)

    final_status = page.text_content(elms.CONNECTION_STATUS)
    assert "Disconnected" in final_status, f"Соединение не разорвано: {final_status}"

    # 7. Проверка возврата в начальное состояние
    assert page.locator(elms.CONNECT_BUTTON).is_enabled(), "Кнопка 'Connect' не вернулась в активное состояние"
    assert page.locator(elms.DISCONNECT_BUTTON).is_disabled(), "Кнопка 'Disconnect' осталась активной"
    assert page.locator(elms.MESSAGE_INPUT).is_disabled(), "Поле ввода сообщений осталось разблокированным"
    assert page.locator(elms.SEND_BUTTON).is_disabled(), "Кнопка 'Send' осталась активной"

    # 8. Фиксация результата
    allure.attach(
        f"Начальное состояние: {initial_status}\n"
        f"Состояние после подключения: {connected_status}\n"
        f"Отправленное сообщение: {test_message}\n"
        f"Эхо‑ответ: {received_message.text_content()}\n"
        f"Финальное состояние: {final_status}\n"
        f"Все элементы управления корректно переключаются",
        name="Детали проверки WebSocket",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/web_soc_page.png")
    allure.attach.file(
        "./screenshots/web_soc_page.png",
        name="WebSocket Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )