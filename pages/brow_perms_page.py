# pages/browser_permissions_page.py
class BrowPermsPageElms:
    # Заголовок и описание
    HEADER = "//h3[contains(text(), 'Browser Permissions')]"
    DESCRIPTION = "//p[contains(text(), 'Some features need the user\'s permission.')]"

    # Таблица состояний разрешений
    PERMISSION_TABLE = "//table[@id='permission-states']"
    TABLE_HEADERS = "//table[@id='permission-states']//th"
    TABLE_ROWS = "//table[@id='permission-states']//tbody/tr"

    # Элементы состояний разрешений (шаблон для динамического формирования)
    STATE_PREFIX = "state-"  # Префикс для ID элементов состояний
    GEOLOCATION_STATE = f"//td[contains(@id, '{STATE_PREFIX}geolocation')]"
    NOTIFICATIONS_STATE = f"//td[contains(@id, '{STATE_PREFIX}notifications')]"
    CAMERA_STATE = f"//td[contains(@id, '{STATE_PREFIX}camera')]"
    MICROPHONE_STATE = f"//td[contains(@id, '{STATE_PREFIX}microphone')]"
    CLIPBOARD_READ_STATE = f"//td[contains(@id, '{STATE_PREFIX}clipboard-read')]"

    # Кнопки уведомлений
    BUTTON_NOTIF = "//button[@id='ask-notifications']"
    NOTIFICATIONS_RESULT = "//p[@id='notifications-result']"

    # Элементы буфера обмена
    FIELD = "//input[@id='clipboard-text' and @type='text']"
    BUTTON_COPY = "//button[@id='copy']"
    BUTTON_PASTE = "//button[@id='paste']"
    CLIPBOARD_RESULT = "//p[@id='clipboard-result']"

    # Кнопки камеры
    BUTTON_CAMERA_ON = "//button[@id='start-camera']"
    BUTTON_CAMERA_OFF = "//button[@id='stop-camera']"

    # Видео и статусы камеры
    VIDEO = "//video[@id='camera-video']"
    CAMERA_RESULT = "//p[@id='camera-result']"
    CAMERA_STATUS_OFF = "//p[@id='camera-result'][contains(text(), 'Camera off')]"
    CAMERA_STATUS_ON = "//p[@id='camera-result'][contains(text(), 'Camera on')]"
    CAMERA_STATUS_BLOCKED = "//p[@id='camera-result'][contains(text(), 'Camera blocked')]"

    # Секции страницы — для структурной проверки
    NOTIFICATIONS_SECTION = "//h4[contains(text(), 'Notifications')]/following-sibling::*"
    CLIPBOARD_SECTION = "//h4[contains(text(), 'Clipboard')]/following-sibling::*"
    CAMERA_SECTION = "//h4[contains(text(), 'Camera')]/following-sibling::*"

    # Вспомогательные элементы страницы
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class BrowPermsPage:
    url = "https://the-internet.herokuapp.com/permissions"
