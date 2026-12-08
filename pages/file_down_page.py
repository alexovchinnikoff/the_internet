# pages/file_down_page.py
class FileDownPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'File Downloader')]"

    # --- Контейнер со ссылками на скачивание ---
    DOWNLOAD_CONTAINER = "//div[@id='content']/div[@class='example']"

    # --- Все ссылки на скачивание файлов ---
    ALL_DOWNLOAD_LINKS = "//div[@id='content']/div[@class='example']/a[contains(@href, '/download/')]"

    # --- Конкретные файлы (по имени) ---
    # Изображения
    PNG_FILE = "//a[contains(@href, '.png')]"
    JPG_FILE = "//a[contains(@href, '.jpg')]"  # если появятся

    # Документы
    PDF_FILE = "//a[contains(@href, '.pdf')]"
    XLSX_FILE = "//a[contains(@href, '.xlsx')]"

    # Текстовые файлы и прочие
    TXT_FILE = "//a[contains(@href, '.txt')]"
    JSON_FILE = "//a[contains(@href, '.json')]"
    CSV_FILE = "//a[contains(@href, '.csv')]"

    # Конкретные имена файлов (для точных проверок)
    FILE_1102_PNG = "//a[@href='download/1102__________.png']"
    ONE_MB_DAT = "//a[@href='download/1Mb.dat']"
    SAMPLE_PDF = "//a[@href='download/sample.pdf']"
    EXCEL_XLSX = "//a[@href='download/Excel.xlsx']"
    TEST_DATA_XLSX = "//a[@href='download/TestData.xlsx']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class FileDownPage:
    url = "https://the-internet.herokuapp.com/file_download"