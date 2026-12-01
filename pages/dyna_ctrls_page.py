# pages/dyna_ctrls_page.py
class DynaCtrlsPageElms:
    PAGE_HEADER = "//h4[contains(text(), 'Dynamic Controls')]"
    PAGE_TEXT = "//p[contains(text(), 'This example demonstrates when elements (e.g., checkbox, input field, etc.) are changed asynchronously.')]"
    ADD_REMOVE = "//h4[contains(text(), 'Remove/add')]"
    PAGE_CHECKBOX = "xpath=//input[@type='checkbox']"
    CHECKED_CHECKBOX = "xpath=//input[@type='checkbox' and @checked]"
    ADD_BUTTON = "xpath=//button[contains(text(), 'Add')]"
    REMOVE_BUTTON = "xpath=//button[contains(text(), 'Remove')]"
    ENABLE_DISABLE = "//h4[contains(text(), 'Enable/disable')]"
    ENABLE_BUTTON = "xpath=//button[contains(text(), 'Enable')]"
    DISABLE_BUTTON = "xpath=//button[contains(text(), 'Disable')]"
    ACTIVE_INPUT = "xpath=//input[@type='text']"
    NOT_ACTIVE_INPUT = "xpath=//input[@type='text'][@disabled]"