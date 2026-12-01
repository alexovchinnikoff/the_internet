# pages/d_t_pick_page.py
class DTPickPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Date & Time Pickers')]"
    PAGE_TEXT = "//p[contains(text(), 'The browser draws these pickers, and each browser draws them differently.')]"


class DTPickPage:
    url = "https://the-internet.herokuapp.com/date_pickers"