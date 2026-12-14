# context_menu_page.py

class ContextMenuPageElms:
    HEADER = "xpath=//h3[contains(text(), 'Context Menu')]"
    DESCRIPTION_UPPER = "xpath=//p[contains(text(), 'Context menu items are custom')]"
    DESCRIPTION_LOWER = "xpath=//p[contains(text(), 'Right-click in the box below')]"
    BOX = "xpath=//div[@id='hot-spot']"


class ContextMenuPage:
    url = "https://the-internet.herokuapp.com/checkboxes"