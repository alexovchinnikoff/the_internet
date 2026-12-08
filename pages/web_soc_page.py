# pages/web_soc_page.py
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
    SENT_MESSAGE = ".//li[@class='message sent']"  # Сообщение, отправленное пользователем
    RECEIVED_MESSAGE = ".//li[@class='message received']"  # Эхо‑сообщение от сервера

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"