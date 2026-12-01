# pages/custom_dropdown_page.py
class CustDropPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Custom Dropdown')]"
    PAGE_TEXT = "//p[contains(text(), 'This looks like a select list, but it is made of divs with ARIA roles.')]"


class CustDropPage:
    url = "https://the-internet.herokuapp.com/custom_dropdown"