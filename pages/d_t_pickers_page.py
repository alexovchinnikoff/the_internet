# pages/d_t_pick_page.py

class DTPickPageElms:
    # --- Заголовок и описание ---
    HEADER = "//h3[contains(text(), 'Date & Time Pickers')]"
    DESCRIPTION_NATIVE = "//p[contains(text(), 'The browser draws these pickers, and each browser draws them differently.')]"
    DESCRIPTION_WIDGET = "//p[contains(text(), 'A picker built with JavaScript.')]"

    # --- Native Inputs (Нативные поля) ---
    FIELD_DATE = "//input[@type='date' and @id='date']"
    FIELD_TIME = "//input[@type='time' and @id='time']"
    FIELD_DATE_TIME = "//input[@type='datetime-local' and @id='datetime']"
    FIELD_MONTH = "//input[@type='month' and @id='month']"
    FIELD_WEEK = "//input[@type='week' and @id='week']"

    # Результат выбора нативных полей
    RESULT_NATIVE = "//p[@id='native-result']"

    # --- Widget (Кастомный виджет) ---
    FIELD_WIDGET = "//input[@id='widget-date' and @placeholder='YYYY-MM-DD']"
    BUTTON_OPEN_CAL = "//button[@id='open-calendar']"

    # --- Элементы Календаря (Grid) ---
    CALENDAR_CONTAINER = "//div[@id='calendar']"  # без условия not(@hidden)
    CALENDAR_HEADER = "//div[@id='calendar-header']"
    CALENDAR_MONTH_LABEL = "//strong[@id='calendar-month']"

    # Кнопки навигации по месяцам
    BTN_PREV_MONTH = "//button[@id='previous-month']"
    BTN_NEXT_MONTH = "//button[@id='next-month']"

    # Сетка дней (tbody)
    CALENDAR_DAYS_BODY = "//tbody[@id='calendar-days']"

    # Все кнопки дней в календаре
    CALENDAR_DAY_BUTTONS = "//table//tbody//button"

    # Поиск конкретной даты по значению (data-date)
    # Пример использования: .format(date_value='2026-04-15')
    CALENDAR_DAY_BY_VALUE = "//button[@data-date='{date_value}']"

    # --- Специфические даты (примеры для быстрых проверок) ---
    # Можно использовать эти локаторы, если нужно проверить конкретную дату без форматирования строки
    DAY_15 = "//button[@data-date='2026-04-15']"
    # Примечание: даты в календаре генерируются динамически.
    # Лучше использовать CALENDAR_DAY_BY_VALUE с подстановкой.


class DTPickPage:
    url = "https://the-internet.herokuapp.com/date_pickers"