# pages/inputs_page.py
class InputsPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Inputs')]"

    # --- Метка (подпись) над полем ввода ---
    LABEL_NUMBER = "//div[@class='example']/p[contains(text(), 'Number')]"

    # --- Поле ввода (тип number) ---
    # ИСПРАВЛЕНО: Упрощен и сделан более читаемым.
    # Поиск по типу input и контексту example.
    FIELD_NUMBER = "//div[@class='example']/input[@type='number']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class InputsPage:
    url = "https://the-internet.herokuapp.com/inputs"