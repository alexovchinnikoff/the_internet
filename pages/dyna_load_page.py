# pages/dyna_load_page.py
class DynaLoadPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Dynamically Loaded Page Elements')]"
    PAGE_TEXT = "//p[contains(text(), 'common to see an action get triggered')]"
    EXAMPLE_1 = "//a[contains(text(), 'Example 1')]"
    EXAMPLE_2 = "//a[contains(text(), 'Example 2')]"