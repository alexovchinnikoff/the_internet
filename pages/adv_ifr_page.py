# pages/adv_ifr_page.py
class AdvIfrPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Advanced Iframes')]"
    PAGE_TEXT = "//p[contains(text(), 'Three kinds of iframes that need more than a plain frame switch.')]"


class AdvIfrPage:
    url = "https://the-internet.herokuapp.com/iframes_advanced/"
