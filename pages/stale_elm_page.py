# pages/stale_elm_page.py

class StaleElmPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Stale Element')]"
    DESCRIPTION = "//p[contains(text(), 'The list below is thrown away and drawn again')]"

    # --- Кнопка перерисовки списка ---
    RERENDER_BUTTON = "//button[@id='rerender' and @class='button']"

    # --- Список элементов (динамически перерисовывается) ---
    ITEMS_LIST = "//ul[@id='items']"

    # --- Отдельные элементы списка ---
    ITEM_1 = "//li[@class='item' and @data-index='1']"
    ITEM_2 = "//li[@class='item' and @data-index='2']"
    ITEM_3 = "//li[@class='item' and @data-index='3']"

    # --- Шаблон для поиска элемента по индексу (для динамического использования) ---
    ITEM_BY_INDEX = "//li[@class='item' and @data-index='{}']"

    # --- Счетчик перерисовок ---
    RENDER_COUNT = "//p[@id='render-count']"

    # --- Статус таймера ---
    TIMER_STATUS = "//p[@id='timer-status']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class StaleElmPage:
    url = "https://the-internet.herokuapp.com/stale_element"