# pages/file_upload_page.py
class FileUploadPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'File Uploader')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//p[contains(text(), 'Choose a file on your system and then click upload. Or, drag and drop a file into the area below.')]"

    # --- Форма загрузки файлов ---
    UPLOAD_FORM = "//form[@method='POST' and @enctype='multipart/form-data']"

    # --- Поле выбора файла ---
    FILE_INPUT = "//input[@id='file-upload' and @type='file']"

    # --- Кнопка отправки ---
    SUBMIT_BUTTON = "//input[@id='file-submit' and @type='submit']"

    # --- Область Drag-and-Drop ---
    DRAG_DROP_AREA = "//div[@id='drag-drop-upload']"

    # --- Элементы Dropzone (появляются после загрузки) ---
    DROPZONE_PREVIEW = "//div[contains(@class, 'dz-preview')]"  # Контейнер превью файла
    DROPZONE_FILENAME = "//div[contains(@class, 'dz-filename')]/span"  # Имя файла
    DROPZONE_SUCCESS_MARK = "//div[contains(@class, 'dz-success-mark')]"  # Значок успеха

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class FileUploadPage:
    url = "https://the-internet.herokuapp.com/file_upload"