# tests/ui/test_two_factor_log_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.two_factor_log_page import TwoFactorLogPageElms

@allure.feature("Two-Factor Login")
@allure.story("Проверка формы двухфакторной аутентификации")
@allure.title("Тест: Заполнение формы и переход к вводу кода")
def test_two_factor_login_flow(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_TWOFACTORLOG)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
    elms = TwoFactorLogPageElms()


    # 2. Проверка заголовка и подзаголовка
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.SUBHEADER).is_visible(), "Подзаголовок не виден"

    # 3. Проверка наличия формы
    assert page.locator(elms.LOGIN_FORM).is_visible(), "Форма логина не найдена"

    # 4. Проверка полей ввода и меток
    assert page.locator(elms.USERNAME_INPUT).is_visible(), "Поле username не видно"
    assert page.locator(elms.PASSWORD_INPUT).is_visible(), "Поле password не видно"
    assert page.locator(elms.USERNAME_LABEL).is_visible(), "Метка username не видна"
    assert page.locator(elms.PASSWORD_LABEL).is_visible(), "Метка password не видна"

    # 5. Сценарий: Заполнение формы тестовыми данными
    page.fill(elms.USERNAME_INPUT, "tomsmith")
    page.fill(elms.PASSWORD_INPUT, "SuperSecretPassword!")

    # 6. Сценарий: Отправка формы и переход на следующую страницу
    page.click(elms.SUBMIT_BUTTON)
    page.wait_for_load_state("networkidle")

    # Проверяем, что перешли на страницу аутентификации
    current_url = page.url
    expected_url_prefix = "https://the-internet.herokuapp.com/two_factor/authenticate"
    assert current_url.startswith(expected_url_prefix), f"Переход не выполнен. Ожидался URL с {expected_url_prefix}, получен: {current_url}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 7. Фиксация результата
    allure.attach(
        f"Заголовок: {page.text_content(elms.PAGE_HEADER)}\n"
        f"Подзаголовок: {page.text_content(elms.SUBHEADER)}\n"
        f"Форма логина найдена и заполнена\n"
        f"Переход выполнен: {current_url}",
        name="Детали проверки Two-Factor Login",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/two_factor_log_page.png")
    allure.attach.file(
        "./screenshots/two_factor_log_page.png",
        name="Two-Factor Login Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )