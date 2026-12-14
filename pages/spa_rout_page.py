# pages/spa_rout_page.py

class SpaRoutPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'SPA Routing')]"
    DESCRIPTION = "//p[contains(text(), 'The links change the URL with the History API')]"

    # --- Навигация SPA (Single Page Application) ---
    SPA_NAV = "//nav[@id='spa-nav']"
    HOME_LINK = "//a[@href='/spa' and @data-view='home']"
    ABOUT_LINK = "//a[@href='/spa/about' and @data-view='about']"
    CONTACT_LINK = "//a[@href='/spa/contact' and @data-view='contact']"

    # --- Область отображения контента SPA ---
    SPA_VIEW_CONTAINER = "//div[@id='spa-view']"
    VIEW_TITLE = "//h4[@id='view-title']"
    VIEW_TEXT = "//p[@id='view-text']"

    # --- Счётчик навигаций ---
    PAGE_LOADS = "//p[@id='page-loads']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class SpaRoutPage:
    url = "https://the-internet.herokuapp.com/spa"