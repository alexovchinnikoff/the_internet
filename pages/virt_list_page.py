# pages/virt_list_page.py

class VirtListPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Virtualized List')]"
    DESCRIPTION = "//p[contains(text(), 'This list has 10,000 items, but only the rows you can see')]"

    # --- Контейнер виртуального списка и вспомогательные элементы ---
    VIEWPORT = "//div[@id='viewport' and @role='list']"
    SPACER = "//div[@id='spacer']"
    RENDERED_RANGE = "//p[@id='rendered-range']"

    # --- Шаблон для поиска строки по индексу (динамический) ---
    # Примечание: строки создаются динамически при скролле.
    # Прямой поиск по тексту 'Item N' может не сработать, если элемент ещё не отрендерен.
    VIRTUAL_ROW_BY_INDEX = "//div[@class='virtual-row' and @data-index='{}']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class VirtListPage:
    url = "https://the-internet.herokuapp.com/virtual_list"