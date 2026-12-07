# tests/ui/test_digest_auth_page_open.py
import pytest
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.digest_auth_page import DigestAuthPage, DigestAuthPageElms

@pytest.mark.usefixtures("context")
@pytest.mark.parametrize("context", [{"username": "admin", "password": "admin"}], indirect=True)

@allure.feature("Работа с авторизацией — HTTP Digest Auth")
@allure.story("Проверка доступа к странице с Digest Authentication")
@allure.title("Тест: Успешный доступ к странице Digest Auth с автоматической авторизацией")
@allure.description(
    "Сценарий теста: "
    "1. Переход на страницу, защищенную HTTP Digest Auth (авторизация применяется через контекст браузера). "
    "2. Проверка корректности URL после перехода. "
    "3. Валидация видимости ключевых элементов страницы (заголовок и основной текст). "
    "4. Фиксация результата (скриншот и детали страницы). "
    "Примечание: Таймаут увеличен до 90 000 мс из‑за особенностей сервера Heroku (может просыпаться до 60–70 секунд)."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_digest_auth_page_open(page: Page):
    user = User(page)
    elms = DigestAuthPageElms()
    base_url = DigestAuthPage.url

    with allure.step("1. Переход на страницу (авторизация применяется автоматически)"):
        # Увеличенный таймаут (90 000 мс = 90 секунд) необходим,
        # потому что сервер Heroku на бесплатном тарифе засыпает
        # и может просыпаться до 60–70 секунд. Стандартный таймаут (30 с) недостаточен.
        page.goto(base_url, wait_until="domcontentloaded", timeout=90000)
        user.wait_sec(1)

    with allure.step("2. Валидация контента страницы"):
        page_header = page.locator(elms.PAGE_HEADER)
        page_text = page.locator(elms.PAGE_TEXT)

        assert "/digest_auth" in page.url, f"Неверный URL страницы. Ожидался /digest_auth, но получен {page.url}"
        assert page_header.is_visible(), "Заголовок страницы не виден"
        assert page_text.is_visible(), "Текст страницы не виден"

    with allure.step("3. Фиксация результата (Скриншот и детали состояния)"):
        screenshot_path = "D:/Projects/the_internet/prtscr/open_digest_auth_page_screenshot.png"
        page.screenshot(path=screenshot_path)

        # Прикрепляем скриншот к отчёту Allure
        allure.attach.file(screenshot_path, name="digest_auth_screenshot", attachment_type=allure.attachment_type.PNG)

        # Прикрепляем текстовую информацию вместо print()
        allure.attach(
            f"URL: {page.url}\n"
            f"Заголовок: {page_header.inner_text()}\n"
            f"Текст: {page_text.inner_text()}",
            name="Детали страницы",
            attachment_type=allure.attachment_type.TEXT
        )