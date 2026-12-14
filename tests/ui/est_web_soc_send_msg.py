# tests/ui/test_web_soc_send_msg.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPageElms


@allure.feature("WebSocket — Обмен данными")
@allure.story("Проверка отправки и получения сообщений")
@allure.title("Тест: Отправка сообщения через WebSocket")
def test_websoc_send_msg(page: Page):
    user = User(page)
    elms = WebSocPageElms()

    # ... (Переход на страницу, подключение - можно вынести в fixture или повторить шаги) ...
    # Важно: сначала нужно подключиться!
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_WEBSOC)

    # Локаторы
    status = page.locator(elms.CONNECTION_STATUS)
    connect_btn = page.locator(elms.CONNECT_BUTTON)
    msg_input = page.locator(elms.MESSAGE_INPUT)
    send_btn = page.locator(elms.SEND_BUTTON)
    # Предположим, что есть локатор для списка сообщений или контейнера логов
    # Если в WebSocPageElms нет локатора для логов, его нужно добавить, например:
    # LOGS = "//div[@id='logs']/div" или аналогичный селектор
    logs_locator = page.locator("//div[@id='logs']/div")

    # 1. Подключаемся
    connect_btn.click()
    page.wait_for_timeout(1000)
    assert status.inner_text() == "Connected"

    # 2. Отправляем сообщение
    test_msg = "Hello WS!"
    with allure.step(f"Отправка сообщения: '{test_msg}'"):
        msg_input.fill(test_msg)
        send_btn.click()
        page.wait_for_timeout(500)

    # 3. Проверяем логи
    # Ищем элемент, содержащий наше сообщение
    # Селектор зависит от структуры HTML на странице
    sent_log = logs_locator.filter(has_text=test_msg)
    assert sent_log.count() > 0, f"Сообщение '{test_msg}' не найдено в логах"

    # 4. Проверяем ответ сервера (эхо)
    # Обычно сервер отвечает тем же текстом или с префиксом
    response_log = logs_locator.filter(has_text="Server: " + test_msg)  # Или просто проверяем наличие ответа
    # На the-internet сервер часто пишет просто эхо
    assert response_log.count() > 0 or logs_locator.filter(has_text=test_msg).count() > 1, \
        f"Ответ сервера не получен или не совпадает с отправленным сообщением"

    allure.attach(f"Отправлено: {test_msg}\nЛоги: {logs_locator.inner_text()}", name="Детали обмена",
                  attachment_type=allure.attachment_type.TEXT)