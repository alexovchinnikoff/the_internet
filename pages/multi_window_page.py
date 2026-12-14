# pages/new_window_page.py

class MultiWindowPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Opening a new window')]"

    # --- Ссылка для открытия нового окна ---
    NEW_WINDOW_LINK = "//a[@href='/windows/new' and @target='_blank']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class MultiWindowPage:
    url = "https://the-internet.herokuapp.com/windows"