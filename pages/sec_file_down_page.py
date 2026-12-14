# pages/sec_file_down_page.py

class SecFileDownPageElms:
    # --- Базовые элементы страницы ---
    HEADER = "//h3[text()='Secure File Downloader']"  # Заголовок примера

    # --- Ссылки на файлы для скачивания ---
    # Общий шаблон для поиска всех ссылок
    ALL_DOWNLOAD_LINKS = "//div[@class='example']//a[contains(@href, 'download_secure/')]"

    # Конкретные файлы (если нужно проверять отдельные ссылки)
    FILE_01_PNG = "//a[@href='download_secure/01.png']"
    FILE_1MB_DAT = "//a[@href='download_secure/1Mb.dat']"
    SAMPLE_PDF = "//a[@href='download_secure/sample.pdf']"
    SAMPLE_CSV = "//a[@href='download_secure/sample.csv']"
    SAMPLE_TXT = "//a[@href='download_secure/sample.txt']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"  # Ссылка «Skip to content»
    HOME_LINK = "//a[@class='home-link']"  # Домашняя ссылка
    FOOTER = "//div[@id='page-footer']"  # Подвал страницы
    FLASH_MESSAGES = "//div[@id='flash-messages']"  # Блок сообщений


class SecFileDownPage:
    url = "https://the-internet.herokuapp.com/download_secure"