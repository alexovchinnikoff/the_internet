# tests/ui/test_web_soc_discon_recon.py

import os
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPageElms


@allure.feature("WebSocket — Управление сессией")
@allure.story("Проверка разрыва и восстановления соединения")
@allure.title("Тест: Разрыв и восстановление соединения")
def test_websoc_discon_recon(page: Page):
    user = User(page)
    elms = WebSocPageElms()

    # ... (Переход, подключение) ...
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_WEBSOC)

    status = page.locator(elms.CONNECTION_STATUS)
    connect_btn = page.locator(elms.CONNECT_BUTTON)
    disconnect_btn = page.locator(elms.DISCONNECT_BUTTON)
    msg_input = page.locator(elms.MESSAGE_INPUT)

    # 1. Убеждаемся, что мы подключены
    connect_btn.click()
    page.wait_for_timeout(1000)
    assert status.inner_text() == "Connected"
    assert msg_input.is_enabled()

    with allure.step("Разрыв соединения"):
        disconnect_btn.click()
        page.wait_for_timeout(500)

        assert status.inner_text() == "Disconnected", "Статус не изменился на Disconnected"
        assert disconnect_btn.is_disabled(), "Кнопка Disconnect должна быть неактивна"
        assert msg_input.is_disabled(), "Поле ввода должно быть заблокировано"

    with allure.step("Повторное подключение"):
        connect_btn.click()
        page.wait_for_timeout(1000)

        assert status.inner_text() == "Connected", "Не удалось восстановить соединение"
        assert msg_input.is_enabled(), "Поле ввода не разблокировалось после переподключения"

    allure.attach(f"Статус после дисконнекта: {status.inner_text()}", name="Статус после разрыва",
                  attachment_type=allure.attachment_type.TEXT)