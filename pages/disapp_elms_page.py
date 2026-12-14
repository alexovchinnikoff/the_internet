# pages/disapp_elms_page.py

class DisAppElmsPageElms:
    # Заголовок страницы
    HEADER = "//h3[contains(text(), 'Disappearing Elements')]"

    # Основной текст описания
    DESCRIPTION = "//p[contains(text(), 'This example demonstrates when elements on a page change by disappearing/reappearing on each page load.')]"

    # Элементы навигации (те самые, которые могут исчезать)
    NAV_LINK_HOME = "//a[contains(text(), 'Home')]"
    NAV_LINK_ABOUT = "//a[contains(text(), 'About')]"
    NAV_LINK_CONTACT = "//a[contains(text(), 'Contact')]"
    NAV_LINK_PORTFOLIO = "//a[contains(text(), 'Portfolio')]"
    NAV_LINK_GALLERY = "//a[contains(text(), 'Gallery')]"

    # Все ссылки меню навигации (для проверки количества)
    NAV_LINKS_ALL = "//div[@class='example']//a"

    # Вспомогательные элементы (если нужны для стабильности)
    SKIP_LINK = "//a[@class='skip-link']"
    FOOTER = "//div[@id='page-footer']"


class DisAppElmsPage:
    url = "https://the-internet.herokuapp.com/disappearing_elements"