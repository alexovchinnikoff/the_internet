# pages/large_form_page.py

class LargeFormPageElms:
    # --- Заголовок страницы ---
    HEADER = "//h3[contains(text(), 'Large Form')]"
    DESCRIPTION = "//p[contains(text(), 'A long form with many kinds of fields')]"

    # --- Вспомогательные элементы страницы ---
    SKIP_LINK = "//a[@class='skip-link']"
    HOME_LINK = "//a[@class='home-link']"
    PAGE_FOOTER = "//div[@id='page-footer']"

    # --- Секция 'Account' ---
    FIRST_NAME_LABEL = "//label[@for='first-name']"
    FIRST_NAME_INPUT = "//input[@id='first-name']"

    LAST_NAME_LABEL = "//label[@for='last-name']"
    LAST_NAME_INPUT = "//input[@id='last-name']"

    EMAIL_LABEL = "//label[text()='Email']"
    EMAIL_INPUT = "//input[@type='email']"

    PASSWORD_LABEL = "//label[text()='Password']"
    PASSWORD_INPUT = "//input[@type='password']"

    NICKNAME_INPUT = "//input[@name='nickname']"

    # --- Секция 'Details' ---
    BIRTHDAY_LABEL = "//label[@for='birthday']"
    BIRTHDAY_INPUT = "//input[@id='birthday']"

    AGE_INPUT = "//input[@type='number' and @name='age']"

    COUNTRY_LABEL = "//label[@for='country']"
    COUNTRY_SELECT = "//select[@id='country']"
    COUNTRY_OPTIONS = "//option[@value='{}']"  # Шаблон для выбора страны

    LANGUAGES_SELECT = "//select[@name='languages[]']"

    BIO_LABEL = "//label[@for='bio']"
    BIO_TEXTAREA = "//textarea[@id='bio']"

    # --- Секция 'Preferences' ---
    CONTACT_LABEL = "//p[text()='Contact me by']"
    CONTACT_EMAIL_RADIO = "//input[@name='contact' and @value='email']"
    CONTACT_PHONE_RADIO = "//input[@name='contact' and @value='phone']"
    CONTACT_NONE_RADIO = "//input[@name='contact' and @value='none']"

    INTERESTS_LABEL = "//p[text()='Interests']"
    INTEREST_TESTING_CHECKBOX = "//input[@class='interest' and @value='testing']"
    INTEREST_AUTOMATION_CHECKBOX = "//input[@class='interest' and @value='automation']"
    INTEREST_DEVOPS_CHECKBOX = "//input[@class='interest' and @value='devops']"

    EXPERIENCE_LABEL = "//label[contains(text(), 'Years of experience')]"
    EXPERIENCE_VALUE = "//span[@id='experience-value']"
    EXPERIENCE_SLIDER = "//input[@id='experience']"

    FAVORITE_COLOR_LABEL = "//label[text()='Favorite color']"
    FAVORITE_COLOR_INPUT = "//input[@type='color' and @name='color']"

    # --- Секция 'Terms' ---
    TERMS_CHECKBOX = "//input[@id='terms']"
    TERMS_LABEL = "//label[@for='terms']"

    # --- Кнопки формы ---
    SUBMIT_BUTTON = "//button[@id='submit']"
    RESET_BUTTON = "//button[@class='button secondary radius']"

    # --- Скрытые поля ---
    FORM_ID_INPUT = "//input[@name='form_id']"


class LargeFormPage:
    url = "https://the-internet.herokuapp.com/large_form"