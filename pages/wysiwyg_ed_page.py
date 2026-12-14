# pages/wysiwyg_ed_page.py

class WysiwygEdPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'An iFrame containing the TinyMCE WYSIWYG Editor')]"

    # --- Исходный textarea (основа редактора) ---
    EDITOR_TEXTAREA = "//textarea"

    # --- iframe, в котором рендерится TinyMCE ---
    # Примечание: iframe создается динамически,
    # но часто имеет атрибут contenteditable или специфическую структуру.
    # Для работы с контентом внутри редактора мы будем использовать JS API tinymce,
    # поэтому прямой локатор на iframe может быть нестабилен.
    EDITOR_IFRAME = "//iframe"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"

    # --- Элементы внутри редактора (для поиска через frame_locator) ---
    EDITOR_BODY = "body"
    EDITOR_PARAGRAPH = "p"
    EDITOR_HEADING = "h1"


class WysiwygEdPage:
    url = "https://the-internet.herokuapp.com/tinymce"