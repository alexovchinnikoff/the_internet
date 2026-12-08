# pages/key_press_page.py
class KeyPressPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Key Presses')]"

    # --- Элементы взаимодействия ---
    # Поле ввода, на которое вешается событие keydown
    INPUT_FIELD = "//input[@id='target']"

    # --- Область результата (лог) ---
    # Сюда функция log() записывает текст "You entered: ..."
    RESULT_LOG = "//p[@id='result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class KeyPressPage:
    url = "https://the-internet.herokuapp.com/key_presses"