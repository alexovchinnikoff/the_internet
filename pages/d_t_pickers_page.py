# pages/d_t_pick_page.py
class DTPickPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Date & Time Pickers')]"
    PAGE_TEXT = "//p[contains(text(), 'The browser draws these pickers, and each browser draws them differently.')]"
    FIELD_DATE = "//input[@type='date'][@id='date']"
    FIELD_TIME = "//input[@type='time'][@id='time']"
    FIELD_DATE_TIME = "//input[@type='datetime-local'][@id='datetime']"
    FIELD_MONTH = "//input[@type='month'][@id='month']"
    FIELD_WEEK = "//input[@type='week'][@id='week']"
    FIELD_YMD = "//input[@type='text'][@id='widget-date'][@placeholder='YYYY-MM-DD']"
    BUTTON = "//button[@id='open-calendar']"

class DTPickPage:
    url = "https://the-internet.herokuapp.com/date_pickers"