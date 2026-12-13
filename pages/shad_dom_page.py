# pages/shad_dom_page.py
class ShadDomPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h1[text()='Simple template']"

    # --- Шаблон (template) ---
    TEMPLATE = "//template[@id='my-paragraph']"
    TEMPLATE_STYLE = "//template[@id='my-paragraph']//style"
    TEMPLATE_PARAGRAPH = "//template[@id='my-paragraph']//p"
    TEMPLATE_SLOT = "//template[@id='my-paragraph']//slot[@name='my-text']"

    # --- Кастомные элементы (Web Components) ---
    CUSTOM_ELEMENT = "//my-paragraph"
    FIRST_CUSTOM_ELEMENT = "(//my-paragraph)[1]"
    SECOND_CUSTOM_ELEMENT = "(//my-paragraph)[2]"

    # --- Содержимое слотов (light DOM) ---
    FIRST_SLOT_CONTENT = "//my-paragraph[1]//span[@slot='my-text']"
    SECOND_SLOT_CONTENT = "//my-paragraph[2]//ul[@slot='my-text']"

    # --- Элементы внутри Shadow DOM ---
    # Примечание: прямой XPath к элементам внутри shadowRoot невозможен.
    # Эти селекторы используются только как основа для JS-запросов через page.evaluate
    SHADOW_PARAGRAPH = "p"
    SHADOW_SLOT_DEFAULT_TEXT = "//p/text()"  # Для проверки fallback-текста

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class ShadDOMPage:
    url = "https://the-internet.herokuapp.com/shadowdom"