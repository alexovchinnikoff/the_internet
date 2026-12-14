# tests/ui/test_redirect_link_page_open.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.redirection_page import RedirectionPageElms

@allure.feature("Redirection")
@allure.story("Проверка редиректа по ссылке")
@allure.title("Тест: Переход по ссылке с редиректом")
def test_redirection(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_REDIRECTLINK)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = RedirectionPageElms()

    # 2. Проверка заголовка и описания
    assert page.locator(elms.PAGE_HEADER).is_visible(), "Заголовок не виден"
    assert page.locator(elms.PAGE_DESCRIPTION).is_visible(), "Описание не видно"

    # 3. Проверка наличия ссылки для редиректа
    assert page.locator(elms.REDIRECT_LINK).is_visible(), "Ссылка для редиректа не видна"

    # 4. Клик по ссылке и ожидание редиректа
    with page.expect_navigation(timeout=10000):
        page.click(elms.REDIRECT_LINK)

    # 5. Проверка URL после редиректа
    # Ожидается, что редирект приведёт на страницу статусов
    expected_url_pattern = "status_codes"
    assert expected_url_pattern in page.url, \
        f"Ожидается URL с '{expected_url_pattern}', но получен: {page.url}"

    with allure.step("4. Валидация URL и контента"):
        assert "/abtest" in page.url, "Неверный URL: страница не перешла на /abtest"

        header_text = header_locator.inner_text()
        text_text = text_locator.inner_text()

    # 6. Фиксация результата
    allure.attach(
        f"Исходный URL: {page.url}\n"
        f"Редирект выполнен успешно",
        name="Детали проверки Redirection",
        attachment_type=allure.attachment_type.TEXT
    )

    page.screenshot(path="./screenshots/redirection_page.png")
    allure.attach.file(
        "./screenshots/redirection_page.png",
        name="Redirection Page Screenshot",
        attachment_type=allure.attachment_type.PNG
    )