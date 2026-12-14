# pages/status_codes_page.py

class StatusCodesPageElms:
    # Заголовок: ищем h3 внутри div.example
    HEADER = "//div[@class='example']//h3"

    # Описание: ищем p внутри div.example
    DESCRIPTION = "//div[@class='example']//p[string-length(normalize-space(.)) > 0]"

    # Список статус‑кодов: ищем ul внутри div.example
    STATUS_CODES_LIST = "//div[@class='example']//ul"

    # Ссылка на IANA: ищем по точному href
    IANA_STATUS_CODES_LINK = "//a[@href='http://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml']"

    # Ссылки на коды: ищем по точному href
    STATUS_200_LINK = "//a[@href='status_codes/200']"
    STATUS_301_LINK = "//a[@href='status_codes/301']"
    STATUS_404_LINK = "//a[@href='status_codes/404']"
    STATUS_500_LINK = "//a[@href='status_codes/500']"

    # Вспомогательные элементы
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class StatusCodesPage:
    url = "https://the-internet.herokuapp.com/status_codes"