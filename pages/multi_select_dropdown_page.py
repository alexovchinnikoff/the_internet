# pages/multiple_select_dropdown_page.py
class MultiSelectDropdownPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Multiple Select Dropdown List')]"
    DESCRIPTION = "//p[contains(text(), 'Hold Ctrl (Cmd on a Mac) or Shift to select more than one option.')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"

    # --- Выпадающий список с множественным выбором ---
    MULTIPLE_DROPDOWN = "//select[@id='multiple-dropdown' and @multiple]"

    # --- Отдельные опции выпадающего списка ---
    OPTION_1 = "//option[@value='1' and text()='Option 1']"
    OPTION_2 = "//option[@value='2' and text()='Option 2']"
    OPTION_3 = "//option[@value='3' and text()='Option 3']"
    OPTION_4 = "//option[@value='4' and text()='Option 4']"

    # --- Шаблон для поиска опции по значению ---
    OPTION_BY_VALUE = "//option[@value='{}']"

    # --- Шаблон для поиска опции по тексту ---
    OPTION_BY_TEXT = "//option[text()='{}']"


class StaleElmPage:
    url = "https://the-internet.herokuapp.com/multiple_dropdown"