# pages/forgot_pass_page.py
class ForgotPassPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h2[contains(text(), 'Forgot Password')]"

    # --- Контейнер формы ---
    FORGOT_PASSWORD_FORM = "//form[@id='forgot_password']"

    # --- Элементы формы ---
    EMAIL_FIELD = "//input[@id='email' and @type='text']"
    SUBMIT_BUTTON = "//button[@id='form_submit']"

    # --- Сообщения и результаты (появляются после отправки) ---
    # Обычно после отправки появляется сообщение об успехе или ошибке
    RESULT_MESSAGE = "//div[@id='flash-messages']//div[contains(@class, 'flash-success') or contains(@class, 'flash-error')]"

    # Конкретные типы сообщений (опционально, для детальных проверок)
    ERROR_MESSAGE = "//div[@id='flash-messages']//div[contains(@class, 'flash-error')]"
    SUCCESS_MESSAGE = "//div[@id='flash-messages']//div[contains(@class, 'flash-success')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class ForgotPassPage:
    url = "https://the-internet.herokuapp.com/forgot_password"