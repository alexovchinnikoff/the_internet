# pages/browser_permissions_page.py
class BrowPermsPageElms:
    # Заголовок и описание
    HEADER = "//h3[contains(text(), 'Browser Permissions')]"
    DESCRIPTION = "//p[contains(text(), 'Some features need the user\'s permission.')]"

    # Таблица состояний разрешений
    TABLE = "//table[@id='permission-states']"

    # Кнопки уведомлений
    BUTTON_NOTIF = "//button[@id='ask-notifications']"

    # Поле ввода и кнопки буфера обмена
    # ИСПРАВЛЕНО: убрана лишняя скобка в конце
    FIELD = "//input[@id='clipboard-text' and @type='text']"
    BUTTON_COPY = "//button[@id='copy']"
    BUTTON_PASTE = "//button[@id='paste']"

    # Кнопки камеры
    BUTTON_CAMERA_ON = "//button[@id='start-camera']"
    BUTTON_CAMERA_OFF = "//button[@id='stop-camera']"

    # Видео и статусы камеры
    VIDEO = "//video[@id='camera-video']"

    # Статусы камеры (текстовые проверки)
    CAMERA_STATUS_OFF = "//p[@id='camera-result'][contains(text(), 'Camera off')]"
    CAMERA_STATUS_ON = "//p[@id='camera-result'][contains(text(), 'Camera on')]"
    CAMERA_STATUS_BLOCKED = "//p[@id='camera-result'][contains(text(), 'Camera blocked')]"


class BrowPermsPage:
    url = "https://the-internet.herokuapp.com/permissions"
