# pages/float_menu_page.py

class FloatMenuPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Floating Menu')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//div[@class='scroll large-10 columns large-centered']/p[1]"

    # --- Контейнер меню ---
    MENU_CONTAINER = "//div[@id='menu']"

    CONTENT_BLOCK = "//div[@class='scroll large-10 columns large-centered']/p[1]"

    # --- Список пунктов меню ---
    MENU_LIST = "//div[@id='menu']/ul"

    # --- Все ссылки в меню ---
    ALL_MENU_LINKS = "//div[@id='menu']/ul/li/a"

    # --- Конкретные ссылки по тексту ---
    HOME_LINK_IN_MENU = "//a[contains(@href, '#home') and contains(text(), 'Home')]"
    NEWS_LINK_IN_MENU = "//a[contains(@href, '#news') and contains(text(), 'News')]"
    CONTACT_LINK_IN_MENU = "//a[contains(@href, '#contact') and contains(text(), 'Contact')]"
    ABOUT_LINK_IN_MENU = "//a[contains(@href, '#about') and contains(text(), 'About')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class FloatMenuPage:
    url = "https://the-internet.herokuapp.com/floating_menu"