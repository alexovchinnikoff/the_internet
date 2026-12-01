# pages/dyna_cont_page.py
class DynaContPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Dynamic Content')]"
    PAGE_TEXT = "//p[contains(text(), 'This example demonstrates')]"
    MAKE_STATIC =   "//a[contains(text(), 'click here')]"
    PAGE_IMAGES = "xpath=//img[contains(@src, '.jpg')]"
    TEXT = "//div[@class='large-10 columns']"
    TEXT_UP = "//div[@class='large-10 columns']"
    TEXT_MID = "//div[@class='large-10 columns']"
    TEXT_LOW = "//div[@class='large-10 columns']"
