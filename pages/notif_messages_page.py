# pages/notif_messages_page.py

class NotifMessagesPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Notification Message')]"
    DESCRIPTION = "//p[contains(text(), 'The message displayed above the heading is a notification message')]"

    # --- Ссылка для перезагрузки сообщения ---
    RELOAD_MSG_LINK = "//a[contains(@href, '/notification_message')]"

    # --- Уведомление (flash-сообщение) ---
    NOTIFICATION_MSG = "//div[@id='flash' and contains(@class, 'flash')]"
    NOTIFICATION_TEXT = "//div[@id='flash' and contains(@class, 'flash')]//text()"
    NOTIFICATION_CLOSE_BTN = "//a[@class='close' and @aria-label='Close']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class NotifMessagesPage:
    url = "https://the-internet.herokuapp.com/stale_element"