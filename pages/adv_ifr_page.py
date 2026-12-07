# pages/adv_ifr_page.py
class AdvIfrPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Advanced Iframes')]"
    PAGE_TEXT = "//p[contains(text(), 'Three kinds of iframes that need more than a plain frame switch.')]"
    IFRAME = "iframe#sandboxed-frame"
    SB_BUTTON_OFF = "//button[@id='send-message'][@type='button'][contains(text(), 'Send a message to the page')]"
    SB_BUTTON_ON = "//button[@id='send-message'][@type='button'][contains(text(), 'Message sent')]"
    FIELD = "//iframe[@id='srcdoc-frame']/input[@id='srcdoc-input'][@placeholder='Type here']"
    IS_BUTTON_OFF = "//h4[@id='frame-title']/button[@id='send-message'][@type='button'][contains(text(), 'Send a message to the page')]"
    IS_BUTTON_ON = "//h4[@id='frame-title']/button[@id='send-message'][@type='button'][contains(text(), 'Message sent')]"


class AdvIfrPage:
    url = "https://the-internet.herokuapp.com/iframes_advanced/"
