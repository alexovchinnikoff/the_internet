# pages/chat_page.py

class ChatPageElms:
    # Заголовок и описание
    HEADER = "//h3[contains(text(), 'Chat')]"
    DESCRIPTION = "//p[contains(text(), 'People in the same room chat in real time over a WebSocket.')]"

    # Статус соединения
    STATUS_ELEMENT = "//span[@id='status']"
    STATUS_CONNECTING = "//span[@id='status'][contains(text(), 'Connecting')]"
    STATUS_CONNECTED = "//span[@id='status'][contains(text(), 'Connected')]"
    STATUS_DISCONNECTED = "//span[@id='status'][contains(text(), 'Disconnected')]"

    # Название комнаты
    ROOM_NAME = "//strong[@id='room']"

    # Форма ввода имени
    FIELD_NAME = "//input[@id='name' and @type='text']"
    BUTTON_JOIN = "//button[@id='join' and contains(text(), 'Join')]"

    # Форма отправки сообщений
    FIELD_MESSAGE = "//input[@id='message' and @type='text']"
    BUTTON_SEND = "//button[@id='send' and contains(text(), 'Send')]"

    # Состояния элементов (включены/отключены)
    FIELD_NAME_DISABLED = "//input[@id='name' and @disabled]"
    BUTTON_JOIN_DISABLED = "//button[@id='join' and @disabled]"
    FIELD_MESSAGE_DISABLED = "//input[@id='message' and @disabled]"
    BUTTON_SEND_DISABLED = "//button[@id='send' and @disabled]"

    # Список сообщений
    ALL_MESSAGES = "//ul[@id='messages']/li"
    USER_MESSAGE = "//li[@class='message']//span[@class='author'][contains(text(), '{username}')]"
    SYSTEM_NOTICE = "//li[@class='notice']"
    SPECIFIC_MESSAGE = "//li[@class='message']//span[@class='text'][contains(text(), '{message}')]"


class ChatPage:
    url = "https://the-internet.herokuapp.com/chat"