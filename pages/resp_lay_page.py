# pages/resp_lay_page.py
class RespLayPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Responsive Layout')]"
    DESCRIPTION = "//p[contains(text(), 'Make the window narrower than 640 pixels')]"

    # --- Шапка сайта (header) ---
    SITE_HEADER = "//header[@id='site-header']"
    BRAND_NAME = "//span[@class='brand']"

    # --- Кнопка переключения меню (для мобильного режима) ---
    MENU_TOGGLE = "//button[@id='menu-toggle' and @aria-label='Menu']"
    MENU_TOGGLE_ARIA_EXPANDED = "//button[@id='menu-toggle']/@aria-expanded"

    # --- Навигация (site-nav) ---
    SITE_NAV = "//nav[@id='site-nav']"
    HOME_LINK = "//a[@href='#home']"
    PRODUCTS_LINK = "//a[@href='#products']"
    PRICING_LINK = "//a[@href='#pricing']"
    CONTACT_LINK = "//a[@href='#contact']"

    # --- Индикатор текущего макета ---
    LAYOUT_NAME = "//span[@id='layout-name']"

    # --- Результат клика по меню ---
    NAV_RESULT = "//p[@id='nav-result']"

    # --- Карточки (cards) ---
    CARDS_CONTAINER = "//div[@id='cards']"
    CARD_1 = "//div[@id='card-1']"
    CARD_2 = "//div[@id='card-2']"
    CARD_3 = "//div[@id='card-3']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"