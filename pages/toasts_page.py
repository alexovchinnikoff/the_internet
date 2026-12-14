# pages/toasts_page.py

class ToastsPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Toasts')]"
    DESCRIPTION = "//p[contains(text(), 'Toasts show up in the top right corner and hide themselves after a while')]"

    # --- Поле ввода длительности тоста ---
    DURATION_INPUT = "//input[@id='duration' and @type='number']"

    # --- Кнопки показа тостов ---
    SUCCESS_TOAST_BUTTON = "//button[@id='success-toast' and @class='button success']"
    ERROR_TOAST_BUTTON = "//button[@id='error-toast' and @class='button alert']"
    INFO_TOAST_BUTTON = "//button[@id='info-toast' and @class='button']"

    # --- Контейнер для тостов ---
    TOASTS_CONTAINER = "//div[@id='toasts']"

    # --- Шаблон локатора для конкретного тоста (динамически создаётся) ---
    TOAST_BY_ID = "//div[@id='toast-{}']"

    # --- Элементы внутри тоста ---
    TOAST_CLOSE_BUTTON = ".//button[@class='toast-close']"
    TOAST_MESSAGE = ".//span[@class='toast-message']"

    # --- Счетчик показанных тостов ---
    TOAST_COUNT = "//p[@id='toast-count']"

    # --- Ссылка с примером URL для установки длительности ---
    DURATION_EXAMPLE_LINK = "//a[@href='/toasts?duration=1000']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class ToastsPage:
    url = "https://the-internet.herokuapp.com/toasts"