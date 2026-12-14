# pages/acc_iss_page.py

class AccIssPageElms:
    HEADER = "//h3[contains(text(), 'Accessibility Issues')]"
    DESCRIPTION = "//p[contains(text(), 'This page has accessibility issues on purpose, for testing scanners such as axe.')]"
    DESCRIPTION_FIXED = "//p[contains(text(), 'All issues on this page are fixed.')]"
    HREF = "//a[contains(text(), 'Show the fixed page')]"
    HREF_FIXED = "//a[contains(text(), 'Show the page with issues')]"

    IMAGE = "xpath=//img[contains(@src, '.jpg')]"
    IMAGE_FIXED = "xpath=//img[contains(@src, '.jpg') and @alt = 'Profile photo']"

    TEXT_INPUT = "xpath=//input[@type='text']"
    TEXT_INPUT_LABEL = "xpath=//label[@for='search-input']"

    DROPLIST = "//*[@id='size-select']"
    DROPLIST_LABEL = "//label[@for='size-select']"
    DROPLIST_OPTS = "//*[@id='size-select']/option"
    DROPLIST_OPT1 = "//option[text()='Small']"
    DROPLIST_OPT2 = "//*[@id='size-select']/option[contains(text(), 'Large')]"

    BUTTON = "xpath=//button[@type='button']"
    BUTTON_FIXED = "xpath=//button[@type='button' and @aria-label='Settings']"
    BUTTON_ICON = "xpath=//i[@class='fa fa-cog']"
    BUTTON_ICON_FIXED = "xpath=//i[@class='fa fa-cog' and @aria-hidden='true']"

    ICON_LINK = "//*[@id='icon-link']"
    ICON_LINK_FIXED = "//*[@id='icon-link' and @aria-label='Home']"
    ICON_ICON = "//*[@id='icon-link']/i[@class='fa fa-home']"
    ICON_ICON_FIXED = "//*[@id='icon-link']/i[@class='fa fa-home' and @aria-hidden='true']"

    FAINT_TEXT = "//*[@id='faint-text']"
    FAINT_TEXT_FIXED = "//*[@id='faint-text' and @style='color: #595959;']"

    BAD_ROLE = "//*[@id='bad-role' and @role='buton' ]"
    BAD_ROLE_FIXED = "//*[@id='bad-role' and @role='button' ]"

    SKIP_HEAD = "//*[@id='skipped-heading']"
    SKIP_HEAD_FIXED = "//h4[@id='skipped-heading']"

    TABLE = "xpath=//table"

    THEAD = "xpath=//table/thead"
    THEAD_ROW = "xpath=//table/thead/tr"
    THEAD_HEADERS = "xpath=//table/thead/tr/th"
    AXE_RULE = "xpath=//th[contains(text(), 'axe rule')]"
    ELEMENT = "xpath=//th[contains(text(), 'Element')]"
    PROBLEM = "xpath=//th[contains(text(), 'Problem')]"

    TABLE_BODY = "xpath=//table/tbody"
    TABLE_BODY_ROW = "xpath=//table/tbody/tr"
    TABLE_BODY_HEADERS = "xpath=//table/tbody/tr/td"


class AccIssPage:
    url = "https://the-internet.herokuapp.com/accessibility_issues"