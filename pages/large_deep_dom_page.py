# pages/large_deep_dom_page.py
class LargeDeepDomPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Large & Deep DOM')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//p[contains(text(), 'Some pages have very large and deeply nested page layouts')]"

    # --- Секция "No Siblings" (Глубоко вложенные div) ---
    # Контейнер, содержащий 50 уровней вложенности
    NO_SIBLINGS_CONTAINER = "//div[@class='parent']"

    # Самый глубокий элемент в этой секции
    NO_SIBLINGS_TARGET = "//div[@id='no-siblings']"

    # --- Секция "Siblings" (Много одноуровневых элементов) ---
    # Контейнер с множеством sibling-элементов
    SIBLINGS_CONTAINER = "//div[@id='siblings' and @class='parent large-12 large-centered columns']"

    # Примеры конкретных элементов внутри siblings (для точечной проверки)
    SIBLING_1_1 = "//div[@id='sibling-1.1']"
    SIBLING_1_2 = "//div[@id='sibling-1.2']"
    SIBLING_2_1 = "//div[@id='sibling-2.1']"

    # Локатор для поиска любого sibling-элемента по тексту (например, "1.1")
    SIBLING_BY_TEXT = "//div[contains(@id, 'sibling') and contains(text(), '{text}')]"

    # --- Секция "Table" (Большая таблица) ---
    LARGE_TABLE = "//table[@id='large-table']"

    # Поиск конкретной строки в таблице
    TABLE_ROW = "//tr[@class='row-{index}']"

    # Поиск конкретной ячейки по тексту (например, "1.1")
    TABLE_CELL_BY_TEXT = "//td[contains(text(), '{text}')]"

    # Поиск ячейки по координатам (row, col) - полезно для валидации структуры
    TABLE_CELL_BY_COORDS = "//tr[@class='row-{row}']/td[@class='column-{col}']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class LargeDeepDomPage:
    url = "https://the-internet.herokuapp.com/large_dom"