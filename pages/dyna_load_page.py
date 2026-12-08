# pages/dyna_load_page.py
class DynaLoadPageElms:
    # --- Страница выбора примеров ---
    HEADER = "//h3[contains(text(), 'Dynamically Loaded Page Elements')]"
    # Используем более общий текст описания, чтобы не сломаться при мелких правках
    DESCRIPTION = "//p[contains(text(), 'It\'s common to see an action get triggered')]"

    # Ссылки на примеры (ведут на разные страницы)
    LINK_EXAMPLE_1 = "//a[contains(@href, '/dynamic_loading/1')]"
    LINK_EXAMPLE_2 = "//a[contains(@href, '/dynamic_loading/2')]"

    # Тексты ссылок (альтернатива, если href изменится)
    LINK_TEXT_EXAMPLE_1 = "//a[contains(text(), 'Example 1: Element on page that is hidden')]"
    LINK_TEXT_EXAMPLE_2 = "//a[contains(text(), 'Example 2: Element rendered after the fact')]"

    # --- Элементы Example 1 (Element on page that is hidden) ---
    # Кнопка запуска
    BTN_START_EX1 = "//div[@id='start']//button[contains(text(), 'Start')]"
    # Индикатор загрузки (появляется после клика)
    LOADING_INDICATOR_EX1 = "//div[@id='loading']"
    # Текст индикатора
    LOADING_TEXT_EX1 = "//div[@id='loading']//text()[contains(., 'Loading...')]"
    # Итоговый элемент (Hello World)
    RESULT_EX1 = "//div[@id='finish']//h4[contains(text(), 'Hello World!')]"

    # --- Элементы Example 2 (Element rendered after the fact) ---
    # Кнопка запуска
    BTN_START_EX2 = "//div[@id='start']//button[contains(text(), 'Start')]"
    # Индикатор загрузки (в примере 2 логика JS немного другая, элемент создается динамически)
    LOADING_INDICATOR_EX2 = "//div[@id='loading']"
    # Итоговый элемент (в примере 2 он вставляется перед loading, но логика проверки та же)
    RESULT_EX2 = "//div[@id='finish']//h4[contains(text(), 'Hello World!')]"

    # --- Вспомогательные локаторы ---
    PAGE_FOOTER = "//div[@id='page-footer']"


class DynaLoadPage:
    url_base = "https://the-internet.herokuapp.com/dynamic_loading"
    url_ex1 = "https://the-internet.herokuapp.com/dynamic_loading/1"
    url_ex2 = "https://the-internet.herokuapp.com/dynamic_loading/2"