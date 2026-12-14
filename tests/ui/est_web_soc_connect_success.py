# tests/ui/test_web_soc_connect_success.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPageElms


@allure.feature("WebSocket — Функциональность")
@allure.story("Проверка установки соединения")
@allure.title("Тест: Установка соединения WebSocket")
def test_websoc_connect_success(page: Page):
    user = User(page)
    elms = WebSocPageElms()

    # ... (Шаги 1-3: Переход и инициализация локаторов - как в базовом тесте) ...

    with allure.step("Переход на страницу и ожидание загрузки"):
        user.open_page(MainPage.url)
        user.click_element(MainPageElms.LINK_WEBSOC)
        page.wait_for_load_state("networkidle")

    header = page.locator(elms.HEADER)
    status = page.locator(elms.CONNECTION_STATUS)
    connect_btn = page.locator(elms.CONNECT_BUTTON)
    disconnect_btn = page.locator(elms.DISCONNECT_BUTTON)
    msg_input = page.locator(elms.MESSAGE_INPUT)
    send_btn = page.locator(elms.SEND_BUTTON)

    # Проверка начального состояния (Disconnected)
    assert status.inner_text() == "Disconnected"
    assert disconnect_btn.is_disabled()
    assert msg_input.is_disabled()

    with allure.step("Инициирование подключения"):
        connect_btn.click()
        # Ждем изменения статуса (таймаут увеличен, т.к. WS может подключаться с задержкой)
        page.wait_for_timeout(2000)
        # Лучше использовать ожидание конкретного текста, если он меняется динамически
        status.wait_for(state="visible", timeout=5000)

    with allure.step("Проверка успешного подключения"):
        assert status.inner_text() == "Connected", f"Статус не изменился на Connected, текущий: {status.inner_text()}"
        assert disconnect_btn.is_enabled(), "Кнопка Disconnect должна стать активной"
        assert msg_input.is_enabled(), "Поле ввода должно стать активным"
        assert send_btn.is_enabled(), "Кнопка Send должна стать активной"

    # Фиксация результатов и скриншот
    allure.attach(f"Статус: {status.inner_text()}", name="Статус соединения",
                  attachment_type=allure.attachment_type.TEXT)
    # ... (код скриншота) ...