# pages/browser_permissions_page.py
class BrowPermsPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Browser Permissions')]"
    PAGE_TEXT = "//p[contains(text(), 'Some features need the user's permission.')]"


class BrowPermsPage:
    url = "https://the-internet.herokuapp.com/permissions"