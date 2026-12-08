# pages/hovers_page.py
class HoversPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Hovers')]"

    # --- Описание функциональности ---
    DESCRIPTION = "//p[contains(text(), 'Hover over the image for additional information')]"

    # --- Контейнеры с фигурами (аватарами) ---
    FIGURE_CONTAINERS = "//div[@class='figure']"

    # --- Изображения аватаров ---
    IMGS = "//div[@class='figure']/img"

    # --- Подписи (появляются при наведении) ---
    FIGCAPTION = "//div[@class='figcaption']"

    # --- Имя пользователя в подписи ---
    USER_NAME = "//div[@class='figcaption']/h5"

    # --- Ссылка «View profile» ---
    PROFILE_LINK = "//div[@class='figcaption']/a[contains(text(), 'View profile')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class HoversPage:
    url = "https://the-internet.herokuapp.com/hovers"