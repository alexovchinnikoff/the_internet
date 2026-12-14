# pages/pointer_events_page.py
class PointerEventsPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Pointer Events')]"
    DESCRIPTION = "//p[contains(text(), 'These widgets use pointer events')]"

    # --- Сортируемый список (Sortable list) ---
    SORTABLE_LIST = "//ul[@id='sortable']"
    SORTABLE_LIST_ITEMS = "//ul[@id='sortable']/li"
    SORTABLE_LIST_ORDER_TEXT = "//p[@id='order']"

    # --- Зона свайпа (Swipe) ---
    SWIPE_AREA = "//div[@id='swipe-area']"
    SWIPE_RESULT_TEXT = "//p[@id='swipe-result']"

    # --- Кнопка долгого нажатия (Long press) ---
    LONG_PRESS_BTN = "//button[@id='long-press' and @class='button']"
    LONG_PRESS_RESULT_TEXT = "//p[@id='press-result']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class StaleElmPage:
    url = "https://the-internet.herokuapp.com/pointer_events"