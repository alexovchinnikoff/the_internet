# pages/autocmplt_page.py

class AutocmpltPageElms:
    HEADER = "xpath=//h3[contains(text(), 'Autocomplete')]"
    DESCRIPTION = "//p[contains(text(), 'Type the start of a fruit name.')]"
    FIELD = "//div[@id='autocomplete-box']//input[@id='autocomplete']"
    SELECTED = "//p[@id='selected'][contains(text(), 'Nothing selected')]"
    LOADING = "//p[@id='status'][contains(text(), 'Loading')]"


class AutocmpltPage:
    url = "https://the-internet.herokuapp.com/autocomplete"
