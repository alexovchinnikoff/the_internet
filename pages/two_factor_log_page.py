# pages/two_factor_log_page.py

class TwoFactorLogPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h2[contains(text(), 'Two-Factor Login')]"  # Исправлено: был h3, в HTML — h2
    DESCRIPTION = "//h4[contains(text(), 'Log in with')]"

    # --- Форма логина ---
    LOGIN_FORM = "//form[@id='two-factor-login']"

    # --- Поля ввода ---
    USERNAME_INPUT = "//input[@id='username' and @name='username']"
    PASSWORD_INPUT = "//input[@id='password' and @type='password']"

    # --- Метки полей ---
    USERNAME_LABEL = "//label[@for='username']"
    PASSWORD_LABEL = "//label[@for='password']"

    # --- Кнопка отправки формы ---
    SUBMIT_BUTTON = "//button[@class='radius' and @type='submit']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class TwoFactorLogPage:
    url = "https://the-internet.herokuapp.com/two_factor"