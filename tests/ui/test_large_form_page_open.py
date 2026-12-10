# tests/ui/test_large_deep_dom_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.large_form_page import LargeFormPageElms

@allure.feature("Large Form")
@allure.story("Заполнение и отправка большой формы")
@allure.title("Тест: Работа с формой с разными типами полей")
def test_large_form_submission(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_LARGEFORM)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = LargeFormPageElms()

    # 1. Переход на страницу
    page.goto("https://the-internet.herokuapp.com/large_form")
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Заполнение секции 'Account'
    page.fill(elms.FIRST_NAME_INPUT, "John")
    page.fill(elms.LAST_NAME_INPUT, "Doe")
    page.fill(elms.EMAIL_INPUT, "john.doe@example.com")
    page.fill(elms.PASSWORD_INPUT, "securepassword123")
    page.fill(elms.NICKNAME_INPUT, "johnd")

    # 4. Заполнение секции 'Details'
    page.fill(elms.BIRTHDAY_INPUT, "1990-01-15")
    page.fill(elms.AGE_INPUT, "33")

    page.click(elms.COUNTRY_SELECT)
    page.locator(elms.COUNTRY_OPTIONS.format("us")).click()

    page.click(elms.LANGUAGES_SELECT)
    page.locator("text=English").click()
    page.locator("text=Spanish").click()

    page.fill(elms.BIO_TEXTAREA, "Software engineer with 10+ years of experience.")

    # 5. Заполнение секции 'Preferences'
    page.click(elms.CONTACT_EMAIL_RADIO)

    page.click(elms.INTEREST_TESTING_CHECKBOX)
    page.click(elms.INTEREST_AUTOMATION_CHECKBOX)

    page.fill(elms.EXPERIENCE_SLIDER, "15")  # Сдвигаем слайдер
    assert page.text_content(elms.EXPERIENCE_VALUE) == "15", "Значение опыта не обновилось"

    page.fill(elms.FAVORITE_COLOR_INPUT, "#3498db")  # Синий цвет

    # 6. Заполнение секции 'Terms'
    page.click(elms.TERMS_CHECKBOX)

    # 7. Отправка формы
    page.click(elms.SUBMIT_BUTTON)
    page.wait_for_navigation()

    # 8. Проверка результата (предполагаем, что после отправки — страница успеха)
    success_message = "//div[contains(text(), 'Form submitted successfully')]"
    assert page.locator(success_message).is_visible(), "Сообщение об успехе не появилось"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 9. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (форма заполнена и отправлена)",
        name="Детали проверки Large Form",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/large_form_page.png")
    allure.attach.file(
        "./screenshots/large_form_page.png",
        name="Large Form Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )