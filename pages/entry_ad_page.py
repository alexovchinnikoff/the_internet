# pages/entry_ad_page.py
class EntryAdPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Entry Ad')]"
    PAGE_TEXT = "//p[contains(text(), 'Displays an ad on page load.')]"
    RE_ENABLE =   "//a[contains(text(), 'click here')]"
    MODAL =  "//div[@class='modal']"