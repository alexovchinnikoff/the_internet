# pages/slow_res_page.py

class SlowResPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Slow Resources')]"
    DESCRIPTION = "//p[contains(text(), 'At times it can take a while for third-party site resources to load')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"

    # --- Элементы, связанные с медленным ресурсом ---
    # Примечание: На этой странице нет интерактивных элементов для проверки самого запроса.
    # Запрос инициируется автоматически через jQuery при загрузке страницы.
    # Локатор ниже можно использовать для проверки, что блок примера существует.
    EXAMPLE_BLOCK = "//div[@class='example']"


class SlowResPage:
    url = "https://the-internet.herokuapp.com/slow"