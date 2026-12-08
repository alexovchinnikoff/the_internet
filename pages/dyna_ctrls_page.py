# pages/dyna_ctrls_page.py
class DynaCtrlsPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h4[contains(text(), 'Dynamic Controls')]"
    DESCRIPTION = "//p[contains(text(), 'This example demonstrates when elements (e.g., checkbox, input field, etc.) are changed asynchronously.')]"

    # --- Секция 1: Remove / Add (Чекбокс) ---
    SECTION_REMOVE_ADD = "//h4[contains(text(), 'Remove/add')]"

    # Контейнер формы чекбокса
    FORM_CHECKBOX = "//form[@id='checkbox-example']"

    # Сам чекбокс (изначально присутствует)
    CHECKBOX_ELEMENT = "//form[@id='checkbox-example']//input[@type='checkbox']"

    # Кнопка в секции чекбокса (текст меняется между 'Remove' и 'Add')
    BTN_CHECKBOX_ACTION = "//form[@id='checkbox-example']//button"

    # Сообщение после действия (появляется динамически)
    MSG_CHECKBOX_RESULT = "//form[@id='checkbox-example']//p[@id='message']"

    # --- Секция 2: Enable / Disable (Инпут) ---
    SECTION_ENABLE_DISABLE = "//h4[contains(text(), 'Enable/disable')]"

    # Контейнер формы инпута
    FORM_INPUT = "//form[@id='input-example']"

    # Поле ввода (изначально disabled)
    INPUT_FIELD = "//form[@id='input-example']//input[@type='text']"

    # Кнопка в секции инпута (текст меняется между 'Enable' и 'Disable')
    BTN_INPUT_ACTION = "//form[@id='input-example']//button"

    # Сообщение после действия
    MSG_INPUT_RESULT = "//form[@id='input-example']//p[@id='message']"

    # --- Индикатор загрузки (общий для обоих сценариев) ---
    # Появляется внутри формы после клика и исчезает через 3 сек
    LOADING_INDICATOR = "//div[@id='loading']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FLASH_MESSAGES = "//div[@id='flash-messages']"
    MAIN_CONTENT = "//div[@id='content' and @role='main']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class DynaCtrlsPage:
    url = "https://the-internet.herokuapp.com/dynamic_controls"