# pages/cook_cons_page.py
class CookConsPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Cookie Consent')]"
    PAGE_TEXT = "//p[contains(text(), 'A cookie banner covers the bottom of the page until you make a choice.')]"


class CookConsPage:
    url = "https://the-internet.herokuapp.com/cookie_consent"