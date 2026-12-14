# pages/seb_soc_page.py

class WebSocPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'WebSocket')]"
    DESCRIPTION = "//p[contains(text(), 'The page talks to the server over a WebSocket')]"

    # --- Кнопки управления соединением ---
    CONNECT_BUTTON = "//button[@id='connect' and @class='button']"
    DISCONNECT_BUTTON = "//button[@id='disconnect' and @class='button secondary']"

    # --- Индикатор состояния соединения ---
    CONNECTION_STATUS = "//p[@id='connection' and @role='status']"

    # --- Форма отправки сообщений ---
    SEND_FORM = "//form[@id='send-form']"
    MESSAGE_INPUT = "//input[@id='message' and @type='text']"
    SEND_BUTTON = "//button[@id='send' and @class='button']"

    # --- Список сообщений ---
    MESSAGES_LIST = "//ul[@id='messages' and @aria-live='polite']"
    SENT_MESSAGE = ".//li[@class='message sent']" # Сообщение, отправленное пользователем RECEIVED_MESSAGE = ".//li[@class='message received']" # Эхо‑сообщение от сервера

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class WebSocPage:
    url = "https://the-internet.herokuapp.com/websocket"

'''
class WebSocPageElms:
    HEADER = "//h3[contains(text(), 'WebSocket')]"
    DESCRIPTION = "//p[contains(text(), 'This page demonstrates a WebSocket connection.')]"
    CONNECTION_STATUS = "//span[@id='status']"  # Или другой селектор для статуса
    CONNECT_BUTTON = "//button[@id='connect']"
    DISCONNECT_BUTTON = "//button[@id='disconnect']"
    MESSAGE_INPUT = "//input[@id='message']"
    SEND_BUTTON = "//button[@id='send']"

    # ВАЖНО: Добавь этот локатор для проверки сообщений
    # Обычно логи находятся в div с id='logs' или类似
    LOGS_CONTAINER = "//div[@id='logs']"
    # Если каждое сообщение - отдельный div внутри контейнера
    LOG_MESSAGE_ITEM = "//div[@id='logs']/div"  
'''
'''
# conftest.py
import pytest
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.web_soc_page import WebSocPageElms


@pytest.fixture
def websoc_page(page: Page):
    user = User(page)
    user.open_page(MainPage.url)
    user.click_element(MainPageElms.LINK_WEBSOC)
    page.wait_for_load_state("networkidle")

    elms = WebSocPageElms()
    # Возвращаем словарь локаторов или объект страницы с уже готовыми локаторами
    return {
        "page": page,
        "elms": elms,
        "header": page.locator(elms.HEADER),
        "status": page.locator(elms.CONNECTION_STATUS),
        "connect_btn": page.locator(elms.CONNECT_BUTTON),
        "disconnect_btn": page.locator(elms.DISCONNECT_BUTTON),
        "msg_input": page.locator(elms.MESSAGE_INPUT),
        "send_btn": page.locator(elms.SEND_BUTTON),
        "logs": page.locator(elms.LOG_MESSAGE_ITEM)  # Добавь этот локатор
    }
'''