# pages/shift_cont_page.py

class ShiftContPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Shifting Content')]"
    DESCRIPTION = "//p[contains(text(), 'These examples demonstrate elements on a page shifting a few pixels')]"

    # --- Ссылки на примеры (целевые страницы) ---
    EXAMPLE_1_MENU = "//a[contains(@href, '/shifting_content/menu')]"
    EXAMPLE_2_IMAGE = "//a[contains(@href, '/shifting_content/image')]"
    EXAMPLE_3_LIST = "//a[contains(@href, '/shifting_content/list')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class ShiftContPage:
    url = "https://the-internet.herokuapp.com/shifting_content"