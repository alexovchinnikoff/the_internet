# pages/dropdown_page.py
class DropDownPageElms:
    # Заголовок страницы
    HEADER = "//h3[contains(text(), 'Dropdown List')]"

    # Нативный выпадающий список (select)
    DROPDOWN_SELECT = "//select[@id='dropdown']"

    # Все опции внутри списка
    DROPDOWN_OPTIONS = "//select[@id='dropdown']/option"

    # Конкретные опции (по значению value)
    OPTION_DEFAULT = "//select[@id='dropdown']/option[@value='']"
    OPTION_1 = "//select[@id='dropdown']/option[@value='1']"
    OPTION_2 = "//select[@id='dropdown']/option[@value='2']"

    # Тексты опций (для проверок через текст)
    OPTION_TEXT_1 = "//select[@id='dropdown']/option[contains(text(), 'Option 1')]"
    OPTION_TEXT_2 = "//select[@id='dropdown']/option[contains(text(), 'Option 2')]"

    # Опция по умолчанию (заглушка)
    OPTION_DEFAULT_TEXT = "//select[@id='dropdown']/option[contains(text(), 'Please select an option')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"


class DropDownPage:
    url = "https://the-internet.herokuapp.com/dropdown"