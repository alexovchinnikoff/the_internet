# pages/form_auth_page.py
class FormAuthPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Login Page')]"
    PAGE_TEXT = "//p[contains(text(), 'This is where you can log into the secure area.')]"
    FIELD_NAME = "//form[@name='login']/input[@type='text'][@id='username']"
    FIELD_PASS = "//form[@name='login']/input[@type='password'][@id='password']"
    BUTTON = "//button[@class='radius'][@type='submit']"