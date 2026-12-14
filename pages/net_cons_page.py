# pages/network_console_page.py

class NetworkConsolePageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Network & Console')]"
    DESCRIPTION = "//p[contains(text(), 'Each button makes the browser do something a test can watch from outside the page')]"

    # --- Кнопки действий ---
    FETCH_JSON_BTN = "//button[@id='fetch-json' and @class='button']"
    FETCH_ERROR_BTN = "//button[@id='fetch-error' and @class='button']"
    LOG_CONSOLE_BTN = "//button[@id='log-console' and @class='button secondary']"
    THROW_ERROR_BTN = "//button[@id='throw-error' and @class='button alert']"
    CSP_VIOLATION_BTN = "//button[@id='csp-violation' and @class='button secondary']"

    # --- Лог событий (список результатов) ---
    EVENT_LOG_LIST = "//ul[@id='event-log']"
    EVENT_LOG_ITEMS = "//ul[@id='event-log']/li"

    # --- Шаблоны для поиска конкретных записей в логе ---
    EVENT_LOG_FETCH_JSON = "//li[@class='fetch-json']"
    EVENT_LOG_FETCH_ERROR = "//li[@class='fetch-error']"
    EVENT_LOG_LOG_CONSOLE = "//li[@class='log-console']"
    EVENT_LOG_THROW_ERROR = "//li[@class='throw-error']"
    EVENT_LOG_CSP_VIOLATION = "//li[@class='csp-violation']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class NetworkConsolePage:
    url = "https://the-internet.herokuapp.com/network_console"