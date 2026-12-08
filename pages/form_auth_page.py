# pages/form_auth_page.py
class FormAuthPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h2[contains(text(), 'Login Page')]"

    # --- Описание страницы (Subheader) ---
    DESCRIPTION = "//h4[@class='subheader'][contains(text(), 'This is where you can log into the secure area.')]"

    # --- Контейнер формы ---
    LOGIN_FORM = "//form[@id='login' and @name='login']"

    # --- Поля ввода ---
    FIELD_USERNAME = "//input[@id='username']"
    FIELD_PASSWORD = "//input[@id='password']"

    # --- Кнопка отправки ---
    LOGIN_BUTTON = "//button[@type='submit' and contains(text(), 'Login')]"

    # --- Сообщения об успехе/ошибке (Flash Messages) ---
    FLASH_MESSAGES_CONTAINER = "//div[@id='flash-messages']"

    # Сообщение об ошибке (класс flash-error)
    ERROR_MESSAGE = "//div[@id='flash-messages']//div[contains(@class, 'flash-error')]"

    # Сообщение об успехе (класс flash-success)
    SUCCESS_MESSAGE = "//div[@id='flash-messages']//div[contains(@class, 'flash-success')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class FormAuthPage:
    url = "https://the-internet.herokuapp.com/login"