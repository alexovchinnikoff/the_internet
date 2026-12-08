# pages/typos_page.py
class TyposPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Typos')]"
    DESCRIPTION = "//p[contains(text(), 'This example demonstrates a typo being introduced')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"