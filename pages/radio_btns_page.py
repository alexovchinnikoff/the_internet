# pages/radio_buttons_page.py

class RadioButtonsPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Radio Buttons')]"

    # --- Форма с радио‑кнопками ---
    RADIO_FORM = "//form[@id='radio-buttons']"

    # --- Группа «Favorite color» ---
    COLOR_LEGEND = "//legend[text()='Favorite color']"
    RED_RADIO = "//input[@id='red' and @name='color']"
    BLUE_RADIO = "//input[@id='blue' and @name='color' and @checked]"
    GREEN_RADIO = "//input[@id='green' and @name='color']"

    # --- Группа «Favorite sport» ---
    SPORT_LEGEND = "//legend[text()='Favorite sport']"
    FOOTBALL_RADIO = "//input[@name='sport' and @value='football']"
    TENNIS_RADIO = "//input[@name='sport' and @value='tennis']"
    HOCKEY_RADIO = "//input[@name='sport' and @value='hockey' and @disabled]"

    # --- Результат выбора ---
    RESULT_TEXT = "//p[@id='result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class RadioButtonsPage:
    url = "https://the-internet.herokuapp.com/radio_buttons"