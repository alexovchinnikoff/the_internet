# pages/modern_file_download_page.py

class ModernFileDownloadPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Modern File Download')]"
    DESCRIPTION = "//p[contains(text(), 'Downloads that')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"

    # --- Секция «Made in the browser» ---
    BLOB_DOWNLOAD_BUTTON = "//button[@id='blob-download' and @class='button']"
    FETCH_DOWNLOAD_BUTTON = "//button[@id='fetch-download' and @class='button']"
    DATA_URL_DOWNLOAD_LINK = "//a[@id='data-url-download' and @class='button secondary']"

    # --- Статус скачивания ---
    DOWNLOAD_STATUS = "//p[@id='download-status' and @role='status']"
    NOTHING_DOWNLOADED_STATUS = "//p[@id='download-status' and text()='Nothing downloaded yet']"

    # --- Секция «Content-Disposition from the server» ---
    DISPOSITION_LINKS_LIST = "//ul[@id='disposition-links']"

    INLINE_FILE_LINK = "//a[contains(@href, '/download_modern/file/inline')]"
    UTF8_FILE_LINK = "//a[contains(@href, '/download_modern/file/utf8')]"
    SPACES_FILE_LINK = "//a[contains(@href, '/download_modern/file/spaces')]"
    NO_NAME_FILE_LINK = "//a[contains(@href, '/download_modern/file/no_name')]"


class ModernFileDownloadPage:
    url = "https://the-internet.herokuapp.com/download_modern"