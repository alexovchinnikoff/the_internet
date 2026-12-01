# pages/hovers_page.py
class HoversPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Hovers')]"
    PAGE_TEXT = "//p[contains(text(), 'Hover over the image for additional information')]"
    IMGS = "//div[@class='figure']/img[contains(@src, '.jpg')]"