# pages/read_only_inputs_page.py

class ReadOnlyInputsPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Read-only Inputs')]"

    # --- Форма ---
    READONLY_FORM = "//form[@id='readonly']"

    # --- Чекбокс для переключения режима read-only ---
    CHECKBOX = "//input[@id='checkbox']"
    CHECKBOX_LABEL = "//label[@for='checkbox']"

    # --- Обычное текстовое поле (становится read-only) ---
    TEXTFIELD = "//input[@id='textfield']"
    TEXTFIELD_LABEL = "//label[@for='textfield']"  # Будет добавлено динамически

    # --- Поле с атрибутом readonly ---
    ALWAYS_READONLY = "//input[@id='always-readonly' and @readonly]"
    ALWAYS_READONLY_LABEL = "//label[@for='always-readonly']"

    # --- Отключённое поле (disabled) ---
    DISABLED_INPUT = "//input[@id='disabled' and @disabled]"
    DISABLED_LABEL = "//label[@for='disabled']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"


class eadOnlyInputsPage:
    url = "https://the-internet.herokuapp.com/readonly"