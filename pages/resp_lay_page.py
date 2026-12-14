# pages/resp_lay_page.py
class RespLayPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Responsive Layout')]"
    DESCRIPTION = "//p[contains(text(), 'Make the window narrower than 640 pixels')]"

    # --- Шапка сайта ---
    SITE_HEADER = "//header[@id='site-header']"
    BRAND_NAME = "//span[@class='brand']"

    # --- Элементы навигации ---
    HOME_LINK_NAV = "//a[@href='#home']"
    PRODUCTS_LINK_NAV = "//a[@href='#products']"
    PRICING_LINK_NAV = "//a[@href='#pricing']"
    CONTACT_LINK_NAV = "//a[@href='#contact']"

    # --- Карточки ---
    CARDS_CONTAINER = "//div[@id='cards']"
    CARD_1 = "//div[@id='card-1']"
    CARD_2 = "//div[@id='card-2']"
    CARD_3 = "//div[@id='card-3']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class RespLayPage:
    url = "https://the-internet.herokuapp.com/responsive"