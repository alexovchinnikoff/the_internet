# pages/locale_tz_page.py

class LocalTZPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Locale & Time Zone')]"
    DESCRIPTION = "//p[contains(text(), 'The server picks the greeting from your browser')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"

    # --- Секция «From the server» ---
    GREETING_TEXT = "//p[@id='greeting']"
    SERVER_LANGUAGE_LABEL = "//p[contains(text(), 'Language:')]"
    SERVER_LANGUAGE_VALUE = "//span[@id='server-language']"

    LANGUAGE_LINKS = "//a[@class='language-link']"
    LANG_LINK_EN = "//a[@class='language-link' and @href='/locale?lang=en']"
    LANG_LINK_ES = "//a[@class='language-link' and @href='/locale?lang=es']"
    LANG_LINK_DE = "//a[@class='language-link' and @href='/locale?lang=de']"
    LANG_LINK_FR = "//a[@class='language-link' and @href='/locale?lang=fr']"
    LANG_LINK_JA = "//a[@class='language-link' and @href='/locale?lang=ja']"

    # --- Секция «From the browser» ---
    BROWSER_LOCALE_TABLE = "//table[@id='browser-locale']"

    BROWSER_LANGUAGE_LABEL = "//tr[1]/td[1]"
    BROWSER_LANGUAGE_VALUE = "//td[@id='browser-language']"

    TIMEZONE_LABEL = "//tr[2]/td[1]"
    TIMEZONE_VALUE = "//td[@id='browser-timezone']"

    DATE_LABEL = "//tr[3]/td[1]"
    DATE_VALUE = "//td[@id='formatted-date']"

    NUMBER_LABEL = "//tr[4]/td[1]"
    NUMBER_VALUE = "//td[@id='formatted-number']"

    PRICE_LABEL = "//tr[5]/td[1]"
    PRICE_VALUE = "//td[@id='formatted-price']"


class LocalTZPage:
    url = "https://the-internet.herokuapp.com/locale"