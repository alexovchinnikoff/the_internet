# pages/abtest_page.py

class ABTestPageElms:
    HEADER = "//h3[contains(text(), 'A/B Test')]"
    DESCRIPTION = "//p[contains(text(), 'Also known as split testing.')]"


class ABTestPage:
    url = "https://the-internet.herokuapp.com/abtest"