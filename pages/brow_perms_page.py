# pages/browser_permissions_page.py
class BrowPermsPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Browser Permissions')]"
    PAGE_TEXT = "//p[contains(text(), 'Some features need the user's permission.')]"
    TABLE = "//table[@id='permission-states']"
    BUTTON_NOTIF = "//button[@id='ask-notifications']"
    FIELD = "//input[@id='clipboard-text'][@type='text')]"
    BUTTON_COPE = "//button[@id='copy']"
    BUTTON_PASTE = "//button[@id='paste']"
    BUTTON_CAMERA_ON = "//button[@id='start-camera']"
    BUTTON_CAMERA_OFF = "//button[@id='stop-camera']"
    VIDEO = "//video[@id='camera-video']"
    CAMERA_STATUS_OFF = "//p[@id='camera-result'][contains(text(), 'Camera off')]"
    CAMERA_STATUS_ON = "//p[@id='camera-result'][contains(text(), 'Camera on')]"
    CAMERA_STATUS_BLOCKED = "//p[@id='camera-result'][contains(text(), 'Camera blocked: NotAllowedError')]"
class BrowPermsPage:
    url = "https://the-internet.herokuapp.com/permissions"