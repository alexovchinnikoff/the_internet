# tests/ui/test_disapp_elms_portfolio_click.py
import allure
from playwright.sync_api import Page
from base.user_client import User
from pages.main_page import MainPage, MainPageElms
from pages.disapp_elms_page import DisAppElmsPageElms

@allure.feature("Навигация по сайту")
@allure.story("Переход на страницу Portfolio с DisApp Elms")
@allure.title("Тест: Переход на страницу Portfolio через DisApp Elms")
@allure.description(
    "Тест проверяет: "
    "1) открытие главной страницы; "
    "2) переход на страницу DisApp Elms; "
    "3) клик по ссылке Portfolio; "
    "4) проверку корректности URL после перехода на страницу Portfolio."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_disapp_elms_portfolio_click(page: Page):
    user = User(page)

    with allure.step("1. Открытие главной страницы"):
        user.open_page(MainPage.url)
        user.wait_sec(1)

    with allure.step("2. Переход на страницу A/B теста"):
        user.click_element(MainPageElms.LINK_DISAPPELMS)
        user.wait_sec(1)

    with allure.step("3. Локализация элементов на странице A/B теста"):
        elms = DisAppElmsPageElms()
        user.click_element(elms.HREF_PORTFOLIO)
        page.wait_for_load_state("networkidle")  # Ждём загрузки страницы Portfolio

    with allure.step("4. Проверка корректности URL после перехода"):
        assert "/portfolio" in page.url, "URL не содержит '/portfolio' — переход на страницу Portfolio не выполнен корректно"

    with allure.step("5. Фиксация результата (скриншот)"):
        # Используем относительный путь — тест будет работать в CI/CD и на разных машинах
        screenshot_path = "./screenshots/disapp_elms_portfolio_click_screenshot.png"
        page.screenshot(path=screenshot_path)
        allure.attach.file(
            screenshot_path,
            name="disapp_elms_portfolio_click_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    # Добавляем информацию в отчёт Allure для удобства анализа
    allure.attach(
        f"Текущий URL после клика: {page.url}",
        name="Финальный URL",
        attachment_type=allure.attachment_type.TEXT
    )