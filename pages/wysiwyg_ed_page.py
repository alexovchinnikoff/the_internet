# pages/wysiwyg_ed_page.py
class WysiwygEdPageElms:
    # --- Заголовок страницы ---
    # В исходном HTML заголовок: "An iFrame containing the TinyMCE WYSIWYG Editor"
    HEADER = "//h3[contains(text(), 'An iFrame containing the TinyMCE WYSIWYG Editor')]"

    # --- Исходный textarea (основа редактора) ---
    EDITOR_TEXTAREA = "//textarea"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"