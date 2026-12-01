# pages/adv_shad_DOM_page.py
class AdvShadDOMPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Advanced Shadow DOM')]"
    PAGE_TEXT = "//p[contains(text(), 'Shadow roots inside shadow roots, a closed shadow root, slots, and a custom element that is part of a form.')]"


class AdvShadDOMPage:
    url = "https://the-internet.herokuapp.com/shadowdom_advanced/"
