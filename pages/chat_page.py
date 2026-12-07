# pages/chat_page.py
class ChatPageElms:
    PAGE_HEADER = "xpath=//div[@class='example']/h3[contains(text(), 'Chat')]"
    PAGE_TEXT = "xpath=//div[@class='example']/p[contains(text(), 'People in the same room chat in real time over a WebSocket.')]"
    FIELD_NAME_ENABLED = "//input[@type='text'][@id='name']"
    BUTTON_JOIN_ENABLED = "//button[@id='join']"
    BUTTON_SEND_ENABLED = "//button[@id='send']"
    FIELD_MESSAGE_ENABLED = "//input[@type='text'][@id='message']"
    FIELD_NAME_DISABLED = "//input[@type='text'][@id='name'][@disabled]"
    BUTTON_JOIN_DISABLED = "//button[@id='join'][@disabled]"
    BUTTON_SEND_DISABLED = "//button[@id='send'][@disabled]"
    FIELD_MESSAGE_DISABLED = "//input[@type='text'][@id='message'][@disabled]"
    POSTED_MESSAGES = "//li[@class='notice'][contains(text(), '//////')]"
class ChatPage:
    url = "https://the-internet.herokuapp.com/challenging_dom"