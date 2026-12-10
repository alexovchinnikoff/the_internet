# tests/ui/test_form_vaid_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.form_val_page import FormValPageElms, FormValPage

@allure.feature("Form Validation")
@allure.story("Проверка валидации формы регистрации")
@allure.title("Тест: Валидация полей и обработка ошибок")
def test_form_validation_scenarios(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FORMVALID)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FormValPageElms()

    # 1. Переход на страницу
    page.goto(FormValPage.url)
    page.wait_for_load_state("networkidle")

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок 'Form Validation' не виден"
    assert page.locator(elms.PAGE_TEXT).is_visible(), "Описание функциональности не видно"

    # 3. Проверка видимости формы и её элементов
    form = page.locator(elms.SIGNUP_FORM)
    assert form.is_visible(), "Форма регистрации не видна"

    assert page.locator(elms.FIELD_USERNAME).is_visible()
    assert page.locator(elms.FIELD_EMAIL).is_visible()
    assert page.locator(elms.FIELD_AGE).is_visible()
    assert page.locator(elms.FIELD_WEBSITE).is_visible()
    assert page.locator(elms.FIELD_PASSWORD).is_visible()
    assert page.locator(elms.CHECKBOX_TERMS).is_visible()
    assert page.locator(elms.SUBMIT_BUTTON).is_visible()

    # --- СЦЕНАРИЙ 1: Проверка клиентской валидации ---
    with allure.step("Сценарий 1: Клиентская валидация (пустые поля)"):
        page.locator(elms.SUBMIT_BUTTON).click()

        # Ждём появления ошибок
        page.wait_for_selector(elms.USERNAME_ERROR, state="visible", timeout=3000)
        page.wait_for_selector(elms.EMAIL_ERROR, state="visible", timeout=3000)

        assert page.locator(elms.USERNAME_ERROR).is_visible(), "Ошибка для поля Username не появилась"
        assert page.locator(elms.EMAIL_ERROR).is_visible(), "Ошибка для поля Email не появилась"

    # --- СЦЕНАРИЙ 2: Серверная валидация (занятый username) ---
    with allure.step("Сценарий 2: Серверная ошибка (занятый username)"):
        page.locator(elms.FIELD_USERNAME).fill("tomsmith")  # Имя уже занято
        page.locator(elms.FIELD_EMAIL).fill("test@example.com")
        page.locator(elms.FIELD_AGE).fill("25")
        page.locator(elms.CHECKBOX_TERMS).click()
        page.locator(elms.SUBMIT_BUTTON).click()

        page.wait_for_selector(elms.USERNAME_ERROR, state="visible", timeout=5000)
        username_error_text = page.locator(elms.USERNAME_ERROR).inner_text()
        assert "already taken" in username_error_text.lower(), f"Ожидалась ошибка 'already taken', но получено: {username_error_text}"

    # --- СЦЕНАРИЙ 3: Успешная отправка формы ---
    with allure.step("Сценарий 3: Успешная регистрация"):
        # Очищаем форму
        page.locator(elms.FIELD_USERNAME).clear()
        page.locator(elms.FIELD_EMAIL).clear()

        # Заполняем валидные данные
        page.locator(elms.FIELD_USERNAME).fill("newuser123")
        page.locator(elms.FIELD_EMAIL).fill("valid@example.com")
        page.locator(elms.FIELD_AGE).fill("30")
        page.locator(elms.FIELD_PASSWORD).fill("SecurePass123!")
        page.locator(elms.FIELD_WEBSITE).fill("https://example.com")
        page.locator(elms.CHECKBOX_TERMS).click()
        page.locator(elms.SUBMIT_BUTTON).click()

        # Ждём сообщения об успехе
        page.wait_for_selector(elms.FORM_RESULT, state="visible", timeout=5000)
        result_text = page.locator(elms.FORM_RESULT).inner_text()
        assert "Account created!" in result_text, f"Ожидалось сообщение 'Account created!', но получено: {result_text}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 4. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (все сценарии пройдены)",
        name="Детали проверки валидации формы",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/form_val_page.png")
    allure.attach.file(
        "./screenshots/form_val_page.png",
        name="Form Validation Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )