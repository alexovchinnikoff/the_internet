# pages/forgot_pass_page.py
class ForgotPassPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Forgot Password')]"
    FIELD = "//div[@class='large-6 small-12 columns']/input[@type='text']"
    BUTTON = "//form[@name='forgot_password']/button[@id='form_submit']"