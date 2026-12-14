# pages/native_dialog_page.py

class NatDialPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Native Dialog')]"

    # ИСПРАВЛЕНО: Точный локатор для описания — параграф сразу после h3
    DESCRIPTION = "//h3[contains(text(), 'Native Dialog')]/following-sibling::p[1]"

    # --- Кнопки управления на основной странице ---
    OPEN_MODAL_BTN = "//button[@id='open-modal' and @class='button']"
    OPEN_NON_MODAL_BTN = "//button[@id='open-non-modal' and @class='button secondary']"
    PAGE_INPUT = "//input[@id='page-input']"
    RESULT_TEXT = "//p[@id='result']"

    # --- Модальный диалог (modal) ---
    MODAL_DIALOG = "//dialog[@id='modal-dialog']"
    MODAL_TITLE = "//h4[@id='modal-title']"
    MODAL_NAME_INPUT = "//input[@id='modal-name' and @name='name']"
    MODAL_CONFIRM_BTN = "//button[@id='modal-confirm' and @class='button']"
    MODAL_CANCEL_BTN = "//button[@id='modal-cancel' and @class='button secondary']"

    # --- Немодальный диалог (non-modal) ---
    NON_MODAL_DIALOG = "//dialog[@id='non-modal-dialog']"
    NON_MODAL_TITLE = "//h4[@id='non-modal-title']"
    NON_MODAL_CLOSE_BTN = "//button[@id='non-modal-close' and @class='button secondary']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class NatDialPage:
    url = "https://the-internet.herokuapp.com/dialog"