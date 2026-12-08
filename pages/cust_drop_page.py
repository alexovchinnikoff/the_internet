# pages/custom_dropdown_page.py
class CustDropPageElms:
    # Заголовок и описание
    HEADER = "//h3[contains(text(), 'Custom Dropdown')]"
    DESCRIPTION = "//p[contains(text(), 'This looks like a select list, but it is made of divs with ARIA roles.')]"

    # Основные элементы управления
    COMBO_BOX = "//div[@id='fruit-combo']"
    COMBO_TEXT = "//div[@id='fruit-combo']"  # Текст внутри кнопки выбора
    COMBO_EXPANDED = "//div[@id='fruit-combo' and @aria-expanded='true']"

    # Список опций (Listbox)
    LISTBOX = "//div[@id='fruit-listbox' and @role='listbox']"

    # Все опции
    ALL_OPTIONS = "//div[@id='fruit-listbox']//div[@class='option' and @role='option']"

    # Конкретные опции
    APPLE = "//div[@id='fruit-apple' and @role='option']"
    BANANA = "//div[@id='fruit-banana' and @role='option']"
    CHERRY = "//div[@id='fruit-cherry' and @role='option' and @aria-disabled='true']"
    MANGO = "//div[@id='fruit-mango' and @role='option']"
    ORANGE = "//div[@id='fruit-orange' and @role='option']"

    # Результат выбора
    RESULT = "//p[@id='result']"
    RESULT_TEXT = "//p[@id='result']/text()"


class CustDropPage:
    url = "https://the-internet.herokuapp.com/custom_dropdown"