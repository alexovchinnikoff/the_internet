# pages/slow_fail_api_page.py

class SlowFailApiPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Slow & Failing API')]"
    DESCRIPTION = "//p[contains(text(), 'Call an API that is slow and fails as often as you choose')]"

    # --- Форма настроек API ---
    API_OPTIONS_FORM = "//form[@id='api-options']"

    # --- Поля ввода и селекты ---
    DELAY_INPUT = "//input[@id='delay']"
    FAIL_INPUT = "//input[@id='fail']"
    STATUS_SELECT = "//select[@id='status']"

    # --- Опция Retry (повторные попытки) ---
    RETRY_CHECKBOX = "//input[@id='retry']"
    RETRY_LABEL = "//label[@for='retry']"

    # --- Кнопка вызова API ---
    CALL_API_BUTTON = "//button[@id='call-api' and @class='button']"

    # --- Статус и результаты ---
    STATUS_TEXT = "//p[@id='status-text' and @role='status']"
    ATTEMPTS_LIST = "//ol[@id='attempts']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class SlowFailApiPage:
    url = "https://the-internet.herokuapp.com/slow_api"