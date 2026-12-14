# pages/sort_data_tab_page.py

class SortDataTabPageElms:
    # --- Заголовок и описание страницы ---
    HEADER = "//h3[contains(text(), 'Data Tables')]"
    DESCRIPTION = "//p[contains(text(), 'Often times when you see a table it contains data which is sortable')]"

    # --- Заголовки примеров ---
    EXAMPLE_1_HEADER = "//h4[text()='Example 1']"
    EXAMPLE_2_HEADER = "//h4[text()='Example 2']"

    # --- Описание примеров ---
    EXAMPLE_1_DESCRIPTION = "//p[contains(text(), 'No Class or ID attributes to signify groupings of rows and columns')]"
    EXAMPLE_2_DESCRIPTION = "//p[contains(text(), 'Class and ID attributes to signify groupings of rows and columns')]"

    # --- Таблицы ---
    TABLE_1 = "//table[@id='table1' and @class='tablesorter']"
    TABLE_2 = "//table[@id='table2' and @class='tablesorter']"

    # --- Заголовки столбцов (для сортировки) ---
    TABLE_1_LAST_NAME_HEADER = "//table[@id='table1']//th[.//span[text()='Last Name']]//span"
    TABLE_1_FIRST_NAME_HEADER = "//table[@id='table1']//th[.//span[text()='First Name']]//span"
    TABLE_1_EMAIL_HEADER = "//table[@id='table1']//th[.//span[text()='Email']]//span"
    TABLE_1_DUE_HEADER = "//table[@id='table1']//th[.//span[text()='Due']]//span"
    TABLE_1_WEB_SITE_HEADER = "//table[@id='table1']//th[.//span[text()='Web Site']]//span"
    TABLE_1_ACTION_HEADER = "//table[@id='table1']//th[.//span[text()='Action']]//span"

    TABLE_2_LAST_NAME_HEADER = "//table[@id='table2']//th[.//span[@class='last-name']]//span"
    TABLE_2_FIRST_NAME_HEADER = "//table[@id='table2']//th[.//span[@class='first-name']]//span"
    TABLE_2_EMAIL_HEADER = "//table[@id='table2']//th[.//span[@class='email']]//span"
    TABLE_2_DUE_HEADER = "//table[@id='table2']//th[.//span[@class='dues']]//span"
    TABLE_2_WEB_SITE_HEADER = "//table[@id='table2']//th[.//span[@class='web-site']]//span"
    TABLE_2_ACTION_HEADER = "//table[@id='table2']//th[.//span[@class='action']]//span"

    # --- Тела таблиц (для работы с данными) ---
    TABLE_1_BODY = "//table[@id='table1']//tbody"
    TABLE_2_BODY = "//table[@id='table2']//tbody"

    # --- Все строки в таблицах ---
    TABLE_1_ROWS = "//table[@id='table1']//tbody//tr"
    TABLE_2_ROWS = "//table[@id='table2']//tbody//tr"

    # --- Конкретные строки по фамилии (для проверки сортировки) ---
    # Таблица 1 — поиск по тексту в первой ячейке
    TABLE_1_ROW_SMITH = "//table[@id='table1']//tr[.//td[text()='Smith']]"
    TABLE_1_ROW_BACH = "//table[@id='table1']//tr[.//td[text()='Bach']]"
    TABLE_1_ROW_DOE = "//table[@id='table1']//tr[.//td[text()='Doe']]"
    TABLE_1_ROW_CONWAY = "//table[@id='table1']//tr[.//td[text()='Conway']]"

    # Таблица 2 — поиск с учётом классов
    TABLE_2_ROW_SMITH = "//table[@id='table2']//tr[.//td[@class='last-name' and text()='Smith']]"
    TABLE_2_ROW_BACH = "//table[@id='table2']//tr[.//td[@class='last-name' and text()='Bach']]"
    TABLE_2_ROW_DOE = "//table[@id='table2']//tr[.//td[@class='last-name' and text()='Doe']]"
    TABLE_2_ROW_CONWAY = "//table[@id='table2']//tr[.//td[@class='last-name' and text()='Conway']]"

    # --- Ячейки в конкретной строке (пример для Smith в таблице 1) ---
    TABLE_1_SMITH_LAST_NAME = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[1]"
    TABLE_1_SMITH_FIRST_NAME = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[2]"
    TABLE_1_SMITH_EMAIL = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[3]"
    TABLE_1_SMITH_DUE = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[4]"
    TABLE_1_SMITH_WEB_SITE = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[5]"
    TABLE_1_SMITH_ACTIONS = "//table[@id='table1']//tr[.//td[text()='Smith']]//td[6]"

    # --- Ссылки действий внутри строк ---
    EDIT_LINK = ".//a[@href='#edit']"
    DELETE_LINK = ".//a[@href='#delete']"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    FOOTER = "//div[@id='page-footer']"

class StaleElmPage:
    url = "https://the-internet.herokuapp.com/tables"