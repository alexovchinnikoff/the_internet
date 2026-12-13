# pages/form_val_page.py
class FormValPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Form Validation')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//p[contains(text(), 'The browser checks the fields first (required, length, pattern, email, number range).')]"

    # --- Контейнер формы ---
    SIGNUP_FORM = "//form[@id='signup']"

    # --- Поля ввода ---
    FIELD_USERNAME = "//input[@id='username']"
    FIELD_EMAIL = "//input[@id='email']"
    FIELD_AGE = "//input[@id='age']"
    FIELD_WEBSITE = "//input[@id='website']"
    FIELD_PASSWORD = "//input[@id='password']"

    # --- Чекбокс «Принять условия» ---
    CHECKBOX_TERMS = "//input[@id='terms']"

    # --- Кнопка отправки ---
    SUBMIT_BUTTON = "//form[@id='signup']//button[@type='submit']"

    # --- Сообщения об ошибках (клиентские и серверные) ---
    # Общие ошибки под каждым полем
    USERNAME_ERROR = "//span[@id='username-error']"
    EMAIL_ERROR = "//span[@id='email-error']"
    AGE_ERROR = "//span[@id='age-error']"
    WEBSITE_ERROR = "//span[@id='website-error']"
    PASSWORD_ERROR = "//span[@id='password-error']"
    TERMS_ERROR = "//span[@id='terms-error']"

    # Общий результат отправки формы
    FORM_RESULT = "//p[@id='result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class FormValPage:
    url = "https://the-internet.herokuapp.com/form_validation"