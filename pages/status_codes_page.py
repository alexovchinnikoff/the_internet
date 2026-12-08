# pages/status_codes_page.py
class StatusCodesPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Status Codes')]"
    DESCRIPTION = "//p[contains(text(), 'HTTP status codes are a standard set of numbers used to communicate from a web server to your browser')]"

    # --- Ссылка на внешнюю документацию ---
    IANA_STATUS_CODES_LINK = "//a[@href='http://www.iana.org/assignments/http-status-codes/http-status-codes.xhtml']"

    # --- Список статус‑кодов с ссылками ---
    STATUS_CODES_LIST = "//ul[preceding-sibling::p[contains(text(), 'Some standard status codes you will run into')]]"

    # --- Отдельные ссылки на статус‑коды ---
    STATUS_200_LINK = "//a[@href='status_codes/200']"
    STATUS_301_LINK = "//a[@href='status_codes/301']"
    STATUS_404_LINK = "//a[@href='status_codes/404']"
    STATUS_500_LINK = "//a[@href='status_codes/500']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"