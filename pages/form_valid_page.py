# pages/frames_page.py
class FormValPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Form Validation')]"
    PAGE_TEXT = "//p[contains(text(), 'The browser checks the fields first (required, length, pattern, email, number range).')]"
    FIELD_NAME = "//form[@id='signup']/input[@type='text'][@id='username']"
    FIELD_EMAIL = "//form[@id='signup']/input[@type='email'][@id='email']"
    FIELD_AGE = "//form[@id='signup']/input[@type='number'][@id='age']"
    FIELD_SITE = "//form[@id='signup']/input[@type='url'][@id='website']"
    FIELD_PASS = "//form[@id='signup']/input[@type='password'][@id='password']"
    CHECKBOX = "//form[@id='signup']/input[@type='checkbox']"
    BUTTON = "//form[@id='signup']/button[@class='radius'][@type='submit']"