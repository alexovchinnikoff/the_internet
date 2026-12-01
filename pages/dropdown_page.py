# pages/dropdown_page.py
class DropDownPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Dropdown List') or contains(text(), 'Custom Dropdown')]"
    DROPLIST = "//*[@id='fruit-combo']"
    VALUES = "//*[@id='fruit-listbox']//div[@role='option']"

    VALUES_SELECTED = "//select[@id='dropdown']/option[@selected]"

    VALUES_DISABLED = "//select[@id='dropdown']/option[@disabled]"

    VALUE_1 = "//div[@class='option' and @id='fruit-apple']"
    VALUE_1_SELECTED = "//div[@class='option' and @id='fruit-apple' and @aria-selected='true']"
    VALUE_1_ONSTOCK = "//div[@class='option' and @id='fruit-apple' and @aria-disabled='false']"

    VALUE_2 = "//div[@class='option' and @id='fruit-banana']"
    VALUE_2_SELECTED = "//div[@class='option' and @id='fruit-banana' and @aria-selected='true']"
    VALUE_2_ONSTOCK = "//div[@class='option' and @id='fruit-banana' and @aria-disabled='false']"

    VALUE_3 = "//div[@class='option' and @id='fruit-cherry']"
    VALUE_3_SELECTED = "//div[@class='option' and @id='fruit-cherry' and @aria-selected='true']"
    VALUE_3_ONSTOCK = "//div[@class='option' and @id='fruit-cherry' and @aria-disabled='false']"

    VALUE_4 = "//div[@class='option' and @id='fruit-mango']"
    VALUE_4_SELECTED = "//div[@class='option' and @id='fruit-mango' and @aria-selected='true']"
    VALUE_4_ONSTOCK = "//div[@class='option' and @id='fruit-mango' and @aria-disabled='false']"

    VALUE_5 = "//div[@class='option' and @id='fruit-orange']"
    VALUE_5_SELECTED = "//div[@class='option' and @id='fruit-orange' and @aria-selected='true']"
    VALUE_5_ONSTOCK = "//div[@class='option' and @id='fruit-orange' and @aria-disabled='false']"