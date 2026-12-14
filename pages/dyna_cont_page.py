# pages/dyna_cont_page.py

class DynaContPageElms:
    HEADER = "//h3[contains(text(), 'Dynamic Content')]"
    DESCRIPTION = "//p[contains(text(), 'This example demonstrates')]"
    MAKE_STATIC =   "//a[contains(text(), 'click here')]"
    PAGE_IMAGES = "xpath=//img[contains(@src, '.jpg')]"
    TEXT = "//div[@class='large-10 columns']"
    TEXT_UP = "//div[@class='large-10 columns']"
    TEXT_MID = "//div[@class='large-10 columns']"
    TEXT_LOW = "//div[@class='large-10 columns']"


class DynaContPage:
    url = "https://the-internet.herokuapp.com/dynamic_content"
