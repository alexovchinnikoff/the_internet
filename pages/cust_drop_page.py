# pages/custom_dropdown_page.py
class CustDropPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Custom Dropdown')]"
    PAGE_TEXT = "//p[contains(text(), 'This looks like a select list, but it is made of divs with ARIA roles.')]"
    LISTBOX = "//div[@class='listbox'][@id='fruit-listbox]"
    OPTION = "//div[@class='option']"
    APPLE = "//div[@class='option'][@id='fruit-apple']"
    BANNANA = "//div[@class='option'][@id='fruit-banana']"
    CHERRY = "//div[@class='option'][@id='fruit-cherry']"
    MANGO = "//div[@class='option'][@id='fruit-mango']"
    ORANGE = "//div[@class='option'][@id='fruit-orange']"
    RESULT = "//p[@id='result']"


class CustDropPage:
    url = "https://the-internet.herokuapp.com/custom_dropdown"