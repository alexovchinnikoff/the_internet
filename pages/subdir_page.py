# pages/subdir_page.py

class SubdirPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h1[contains(text(), 'Subdirectories')]"

    # --- Описание текущего местоположения ---
    CURRENT_LOCATION_LABEL = "//p[contains(text(), 'You are here:')]"
    CURRENT_LOCATION_PATH = "//pre[text()='/subdirectories']"

    # --- Список поддиректорий ---
    SUBDIR_LIST = "//ol"

    # --- Ссылки на поддиректории ---
    SUBDIR_ONE_LINK = "//a[@href='/subdirectories/one']"
    SUBDIR_ONE_PATH = "//a[@href='/subdirectories/one']//pre[text()='/subdirectories/one']"

    SUBDIR_TWO_LINK = "//a[@href='/subdirectories/two']"
    SUBDIR_TWO_PATH = "//a[@href='/subdirectories/two']//pre[text()='/subdirectories/two']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"

class SubdirPage:
    url = "https://the-internet.herokuapp.com/subdirectories"