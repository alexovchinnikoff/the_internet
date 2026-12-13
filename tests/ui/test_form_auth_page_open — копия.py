# tests/ui/test_form_auth_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.form_auth_page import FormAuthPageElms, FormAuthPage


@allure.feature("Form Authentication")
@allure.story("Проверка авторизации и обработки ошибок")
@allure.title("Тест: Авторизация и сообщения об ошибках")
def test_form_auth_scenarios(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_FORMAUTH)
        user.wait_sec(1)
    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = FormAuthPageElms()

    # 2. Проверка видимости основных элементов
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_SUBHEADER).is_visible(), "Описание не видно"
    assert page.locator(elms.LOGIN_FORM).is_visible(), "Форма не видна"

    # Данные для входа (из описания страницы)
    valid_user = "tomsmith"
    valid_pass = "SuperSecretPassword!"

    # --- СЦЕНАРИЙ 1: Успешный вход ---
    with allure.step("Сценарий 1: Успешный вход"):
        page.locator(elms.FIELD_USERNAME).fill(valid_user)
        page.locator(elms.FIELD_PASSWORD).fill(valid_pass)
        page.locator(elms.LOGIN_BUTTON).click()

        # Ждем сообщения об успехе
        success_msg = page.locator(elms.SUCCESS_MESSAGE)
        success_msg.wait_for(state="visible", timeout=5000)

        assert success_msg.is_visible(), "Сообщение об успехе не появилось"
        assert "You logged into a secure area!" in success_msg.inner_text(), \
            f"Текст сообщения не совпадает: {success_msg.inner_text()}"

    # Возвращаемся на страницу логина (обычно там есть кнопка Logout или редирект)
    # Для простоты теста просто перезагружаем страницу
    page.goto(FormAuthPage.url)
    page.wait_for_load_state("networkidle")

    # --- СЦЕНАРИЙ 2: Ошибка входа (неверный пароль) ---
    with allure.step("Сценарий 2: Ошибка входа (неверный пароль)"):
        invalid_pass = "WrongPassword123"

        page.locator(elms.FIELD_USERNAME).fill(valid_user)
        page.locator(elms.FIELD_PASSWORD).fill(invalid_pass)
        page.locator(elms.LOGIN_BUTTON).click()

        # Ждем сообщения об ошибке
        error_msg = page.locator(elms.ERROR_MESSAGE)
        error_msg.wait_for(state="visible", timeout=5000)

        assert error_msg.is_visible(), "Сообщение об ошибке не появилось"
        assert "Your username is incorrect!" in error_msg.inner_text() or \
               "Your password is incorrect!" in error_msg.inner_text(), \
            f"Ожидалось сообщение об ошибке, но получено: {error_msg.inner_text()}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 3. Фиксация результата
    allure.attach(
        f"URL: {page.url}\n"
        f"Статус теста: УСПЕХ (оба сценария пройдены)",
        name="Детали проверки авторизации",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/form_auth_page.png")
    allure.attach.file(
        "./screenshots/form_auth_page.png",
        name="Form Auth Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )