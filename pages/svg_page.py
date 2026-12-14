# pages/svg_page.py

class SvgPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'SVG')]"
    DESCRIPTION = "//p[contains(text(), 'An inline SVG chart')]"

    # --- SVG‑контейнер ---
    SVG_CONTAINER = "//*[local-name()='svg' and @id='chart']"
    SVG_TITLE = "//*[local-name()='title' and @id='chart-title']"

    # --- Группы элементов SVG ---
    BARS_GROUP = "//g[@id='bars']"

    # --- Прямоугольные бары (бары продаж фруктов) ---
    BAR_APPLES = "//*[local-name()='rect' and @id='bar-apples']"
    BAR_BANANAS = "//*[local-name()='rect' and @id='bar-bananas']"
    BAR_CHERRIES = "//*[local-name()='rect' and @id='bar-cherries']"

    # --- Круг для переключения цвета ---
    TOGGLE_CIRCLE = "//*[local-name()='circle' and @id='toggle-circle']"
    CIRCLE_LABEL = "//*[local-name()='text' and @id='circle-label']"

    # --- Текстовые метки под барами ---
    APPLES_LABEL = "//*[local-name()='text' and text()='Apples']"
    BANANAS_LABEL = "//*[local-name()='text' and text()='Bananas']"
    CHERRIES_LABEL = "//*[local-name()='text' and text()='Cherries']"

    # --- Результат действий ---
    RESULT_TEXT = "//p[@id='result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class SvgPage:
    url = "https://the-internet.herokuapp.com/svg"