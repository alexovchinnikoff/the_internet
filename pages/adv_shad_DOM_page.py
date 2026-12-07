# pages/adv_shad_DOM_page.py
class AdvShadDOMPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Advanced Shadow DOM')]"
    PAGE_TEXT = "//p[contains(text(), 'Shadow roots inside shadow roots, a closed shadow root, slots, and a custom element that is part of a form.')]"
    CARD_BUTTON = "//button[@id='inner-button'][contains(text(), 'Click me')]"
    AFTER_CLICK = "//p[@id='nested-result'][contains(text(), 'You clicked the button in the inner shadow root')]"
    FIELD = "//input[@id='closed-input'][@placeholder='Closed input')]"
    SLOT = "//slot-card[@id='slot-card']"
    SPAN_1 = "//slot[@name='title'][contains(text(), 'Title from the light DOM')]"
    SPAN_2 = "//slot[@name='title'][contains(body(), 'Body from the light DOM')]"
    SPAN_3 = "//slot[@name='title'][contains(body(), 'Default footer (nothing is slotted here)')]"
    FIELD_NAME = "//input[@type='text'][@id='name']"
    SUBMIT_BUTTON = "//button[@type='submit'][contains(text(), 'Submit')]"
    STAR_1 = "//button[@type='button'][@id='star-1']"
    STAR_2 = "//button[@type='button'][@id='star-2']"
    STAR_3 = "//button[@type='button'][@id='star-3']"
    STAR_4 = "//button[@type='button'][@id='star-4']"
    STAR_5 = "//button[@type='button'][@id='star-5']"

class AdvShadDOMPage:
    url = "https://the-internet.herokuapp.com/shadowdom_advanced/"
