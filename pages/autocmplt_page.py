# pages/autocmplt_page.py
class AdvShadDOMPageElms:
    PAGE_HEADER = "xpath=//h3[contains(text(), 'Autocomplete')]"
    PAGE_TEXT = "//p[contains(text(), 'Type the start of a fruit name.')]"
    FIELD = "//input[@id='autocomplete'][@type='text')]"
    SELECTED = "//p[@id='selected'][contains(text(), 'Nothing selected')]"
    LOADING = "//p[@id='status'][contains(text(), 'Loading')]"
class AutocmpltPage:
    url = "https://the-internet.herokuapp.com/autocomplete"
