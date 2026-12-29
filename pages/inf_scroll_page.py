# pages/inf_scroll_page.py

class InfScrollPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Infinite Scroll')]"

    # --- Контейнер прокрутки ---
    EXAMPLE_CONTAINER = "//div[@class='example']"
    SCROLL_CONTAINER = "//div[@class='example']//div[@class='scroll']"

    # --- Ссылка на следующую страницу ---
    NEXT_PAGE_LINK = "//div[@class='scroll']//a[contains(@href, '/infinite_scroll/1')]"

    # --- Элементы внутри контейнера прокрутки (параграфы и т. п.) ---
    PARAS = "//div[@class='scroll']//div"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class InfScrollPage:
    url = "https://the-internet.herokuapp.com/infinite_scroll"