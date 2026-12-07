# pages/cook_cons_page.py
class CookConsPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Cookie Consent')]"
    PAGE_TEXT = "//p[contains(text(), 'A cookie banner covers the bottom of the page until you make a choice.')]"
    LINK = "//a[@href='/cookie_consent/reset'][@id='reset-consent'][contains(text(), 'Forget my choice')]"
    BANNER = "xpath=//div[@id='cookie-banner']"
    BUTTON_ACCEPT = "//button[@id='accept-all']"
    BUTTON_NECESSARY = "//button[@id='reject-all']"
    BUTTON_CUSTOMIZE = "//button[@id='customize']"

class CookConsPage:
    url = "https://the-internet.herokuapp.com/cookie_consent"